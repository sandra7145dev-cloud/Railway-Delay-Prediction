
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "railway_delay_pipeline.pkl"
DATA_PATH = BASE_DIR / "Data" / "processed" / "railway_modeling_dataset.csv"
ROUTE_PATH = BASE_DIR / "Data" / "processed" / "route_master.csv"

st.set_page_config(
    page_title="Railway Delay Intelligence",
    page_icon="🚆",
    layout="wide"
)

# Load resources
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_data():
    historical_data = pd.read_csv(DATA_PATH)
    route_data = pd.read_csv(ROUTE_PATH)
    return historical_data, route_data

# Sidebar navigation
st.sidebar.title("🚆 Railway Operations")
st.sidebar.write("Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Dashboard",
        "Train Delay Prediction",
        "Historical Analysis",
        "Operational Insights",
        "Model Information"
    ]
)

# Main application
st.title("Railway Delay Intelligence")
st.subheader("Operations Decision Support System")

try:
    model = load_model()
    historical_data, route_data = load_data()

    st.success("System resources loaded successfully!")

    if page == "Dashboard":

        st.header("Operations Dashboard")
        st.write(
            "Overview of historical train journeys and available routes."
        )

        
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Historical Journeys",
                f"{len(historical_data):,}"
            )

        with col2:
            st.metric(
                "Available Trains",
                route_data["train_no_std"].nunique()
            )

        with col3:
            average_delay = historical_data["destination_delay"].mean()

            st.metric(
                "Average Recorded Delay",
                f"{average_delay:.2f} min"
            )

        with col4:
            delayed_journeys = (
                historical_data["destination_delay"] > 60
            ).sum()

            st.metric(
                "Journeys Above 60 Min",
                f"{delayed_journeys:,}"
            )


    
    elif page == "Train Delay Prediction":

        st.header("Train Delay Prediction")
        st.write(
            "Select a train and journey date to estimate its "
            "expected delay at the destination."
        )

        train_options = sorted(route_data["train_no_std"].astype(str).unique())

        selected_train_no = st.selectbox(
         "Select Train",
         train_options,
        format_func=lambda train_no: (
        f"{train_no} - "
        f"{route_data.loc[
            route_data['train_no_std'].astype(str) == train_no,
            'train_name'
        ].iloc[0]}"
    )
)

        # Get selected train's route and schedule
        selected_train = route_data[
            route_data["train_no_std"].astype(str) == selected_train_no
        ].iloc[0]

        # Journey date
        journey_date = st.date_input(
            "Select Journey Date",
            value=pd.Timestamp.today().date()
        )

        # Display journey details
        st.subheader("Journey Details")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Origin", selected_train["origin"])
            st.metric("Destination", selected_train["destination"])

        with col2:
            st.metric("Scheduled Departure", selected_train["departure_time"])
            st.metric("Scheduled Stations", int(selected_train["scheduled_stations"]))

        with col3:
            st.metric(
                "Total Distance",
                f"{selected_train['total_distance_km']} km"
            )
            st.metric(
                "Scheduled Duration",
                f"{selected_train['scheduled_duration_hours']:.2f} hours"
            )

        # Generate prediction
        if st.button("Predict Destination Delay", type="primary"):

            # Automatically prepare the model inputs
            prediction_input = pd.DataFrame([{
                "train_types": selected_train["train_types"],
                "month": journey_date.month,
                "day_of_week": journey_date.weekday(),
                "departure_hour": pd.to_datetime(
                    selected_train["departure_time"],
                    format="%H:%M"
                ).hour,
                "is_overnight": int(
                    selected_train["arrival_day"] >
                    selected_train["departure_day"]
                ),
                "total_distance_km": selected_train["total_distance_km"],
                "scheduled_stations": selected_train["scheduled_stations"],
                "scheduled_duration_min": selected_train["scheduled_duration_min"],
                "origin": selected_train["origin"],
                "destination": selected_train["destination"]
            }])

            predicted_delay = model.predict(prediction_input)[0]

            st.subheader("Prediction Result")

            st.metric(
                "Estimated Destination Delay",
                f"{predicted_delay:.2f} minutes"
            )

            if predicted_delay < 0:
                st.info(
                    f"The system estimates arrival approximately "
                    f"{abs(predicted_delay):.0f} minutes earlier "
                    f"than the scheduled time."
                )
            else:
                st.warning(
                    f"The system estimates arrival approximately "
                    f"{predicted_delay:.0f} minutes later "
                    f"than the scheduled time."
                )

            st.caption(
                "This is a historical-data-based estimate, not a live "
                "train status. Negative estimates are retained as produced "
                "by the prediction system."
            )

            st.warning(
    "Reliability notice: This system may underestimate "
    "extremely high delays. For major disruptions, "
    "verify the situation using operational information "
    "before making decisions."
)


    
    
    elif page == "Historical Analysis":

        st.header("Historical Delay Analysis")

        st.write(
            "Explore historical destination delay patterns "
            "across different months."
        )

        # Chart 1: Average delay by month
        monthly_delay = (
            historical_data.groupby("month")["destination_delay"]
            .mean()
            .reset_index()
        )

        monthly_delay["month_name"] = pd.to_datetime(
            monthly_delay["month"],
            format="%m"
        ).dt.strftime("%B")

        st.subheader("Average Destination Delay by Month")

        st.bar_chart(
            monthly_delay.set_index("month_name")["destination_delay"]
        )

        st.divider()

        

        # Chart 3: Average delay by train category
        st.subheader("Average Destination Delay by Train Category")

        category_delay = (
            historical_data.groupby("train_types")["destination_delay"]
            .mean()
            .sort_values(ascending=False)
        )

        st.bar_chart(category_delay)

       


    
    elif page == "Operational Insights":

        st.header("Operational Insights")

        st.write(
            "Identify routes with higher historical destination delays "
            "to support operational planning."
        )

        # Group journeys by route
        route_insights = (
            historical_data.groupby(
                ["origin", "destination"]
            )
            .agg(
                total_journeys=("destination_delay", "count"),
                average_delay=("destination_delay", "mean")
            )
            .reset_index()
        )

        # Sort routes by average delay
        route_insights = route_insights.sort_values(
            by="average_delay",
            ascending=False
        )

        st.subheader("Routes with Highest Average Destination Delay")

        st.dataframe(
            route_insights.head(10),
            use_container_width=True,
            hide_index=True
        )


    
    elif page == "Model Information":

        st.header("Prediction System Information")

        st.write(
            "Information about the reliability and limitations "
            "of the destination delay estimation system."
        )

        st.subheader("Prediction Performance")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Mean Absolute Error", "31.73 min")

        with col2:
            st.metric("Root Mean Squared Error", "81.77 min")

        with col3:
            st.metric("Prediction Accuracy Indicator", "11.98% R²")

        st.divider()

        st.subheader("How to Interpret the Results")

        st.write(
            "- Mean Absolute Error represents the average absolute "
            "difference between predicted and actual delays."
        )

        st.write(
            "- Predictions are estimates based on historical journey "
            "patterns, not live railway information."
        )

        st.write(
            "- Performance is better for journeys with moderate delays "
            "than for journeys with extremely high delays."
        )

        st.divider()

        st.subheader("System Limitations")

        st.write(
            "- The system currently uses historical data from 23 selected trains."
        )

        st.write(
            "- Severe delays may be underestimated."
        )

        st.write(
            "- Live train status, weather feeds and operational updates "
            "are not currently integrated."
        )

        st.write(
            "- Predictions should support operational judgement, "
            "not replace it."
        )


except Exception as e:
    st.error(f"Error loading application resources: {e}")
