# Railway Delay Intelligence & Operations Decision System

## 1. Project overview

The **Railway Delay Intelligence & Operations Decision System** is a historical-data-based application that estimates the expected arrival delay of a selected train journey before departure.

The project combines railway schedule information, train details, station references and historical delay records to prepare a modelling dataset. A trained prediction pipeline is then used by a Streamlit application to provide an estimated delay and supporting journey information in an operator-friendly interface.

**Current scope:** This is a prototype built using historical data. It does not connect to live railway systems or real-time railway APIs.

## 2. Objectives

- Prepare a usable dataset from historical railway information.
- Identify relevant journey and route characteristics for delay estimation.
- Train and evaluate a machine-learning regression model.
- Package the preprocessing and prediction steps into a reusable model pipeline.
- Provide a simple Streamlit interface for exploring supported trains and estimating journey delay.

## 3. Current dataset

The current processed modelling dataset contains **5,818 historical train journeys** across **23 trains**. A separate route master file contains the route information used by the application.

The raw source files were obtained from the following Kaggle dataset:

**rxydenxd, Indian Railways Delay Dataset**  
https://www.kaggle.com/datasets/rxydenxd/indian-railways-delay-dataset

The four source CSV files used in the project are:

- `train_details.csv`
- `station_full_names.csv`
- `combined_schedule.csv`
- `combined_delay.csv`

For attribution, licensing notes and the role of each source file, see [`DATA_SOURCES.md`](DATA_SOURCES.md).

## 4. Main workflow

1. **Data inspection:** examine the source train, station, schedule and delay files.
2. **Data preparation:** clean and standardize identifiers and relevant fields.
3. **Data integration:** combine train details, station references, schedules and historical delay records.
4. **Journey preparation:** create the project-specific journey-level modelling dataset and route reference file.
5. **Model development:** prepare features and target values, train the regression pipeline and evaluate its predictions.
6. **Pipeline saving:** save the fitted preprocessing and prediction pipeline for reuse.
7. **Application:** load the saved pipeline and processed route data in Streamlit to produce journey delay estimates.

## 5. Application inputs

The current application uses the following 10 journey inputs:

| Input | Description |
|---|---|
| `train_types` | Train category/type |
| `month` | Month of the journey |
| `day_of_week` | Day of the week |
| `departure_hour` | Scheduled departure hour |
| `is_overnight` | Whether the journey is classified as overnight |
| `total_distance_km` | Total scheduled journey distance |
| `scheduled_stations` | Number of scheduled stations/stops |
| `scheduled_duration_min` | Scheduled journey duration in minutes |
| `origin` | Origin station |
| `destination` | Destination station |

The application is intended to help an operator interpret the estimate; users do not need to interact with model-development code.

## 6. Prediction interpretation

The model returns an estimated delay in minutes relative to the scheduled arrival:

- A **positive** value indicates an estimated late arrival.
- A **negative** value indicates an estimated early arrival.
- A value near **zero** indicates an estimated arrival close to the schedule.

These are model estimates based on historical patterns, not guaranteed train-running outcomes.

## 7. Project structure

The main files and folders are organized as follows. Some supporting filenames may vary depending on the final project folder contents.

```text
Railway_Delay_Intelligence/
│
├── app.py
├── README.md
├── DATA_SOURCES.md
├── requirements.txt
│
├── data/
│   ├
│   │
│   └── processed/
│       ├── railway_modeling_dataset.csv
│       └── route_master.csv
│
├── model/
│   └── railway_delay_pipeline.pkl
│
├── notebook/
│   └── model_development.ipynb
│
└── report/
```

The application expects these files at the paths shown:

- `model/railway_delay_pipeline.pkl`
- `data/processed/railway_modeling_dataset.csv`
- `data/processed/route_master.csv`

Keep these paths unchanged unless the corresponding paths in `app.py` are updated as well.

## 8. Technologies

- Python
- Pandas
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

## 9. Installation and setup

### Prerequisites

- Python installed on the computer.
- The project folder and its required data/model files.
- Internet access to install Python packages.

### Create and activate a virtual environment (Windows PowerShell)

From the project root folder:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use the Python executable inside the environment directly or follow your system's virtual-environment activation policy.

### Install the required packages

```powershell
python -m pip install --upgrade pip
python -m pip install streamlit pandas scikit-learn joblib
```

If a complete, tested `requirements.txt` is supplied, install from it instead:

```powershell
python -m pip install -r requirements.txt
```

## 10. Run the Streamlit application

Open a terminal in the project root folder, activate the virtual environment, and run:

```powershell
python -m streamlit run app.py
```

Streamlit will display a local address in the terminal. Open that address in a web browser to use the application.

## 11. Limitations

- Predictions are based on the historical dataset used to develop the model.
- The current prototype does not use live train-running status, live traffic information, weather services or railway APIs.
- The current application supports the trains and routes available in its prepared route data; it does not represent every train in the Indian railway network.
- Prediction quality depends on the coverage, accuracy and representativeness of the source data.
- An estimated delay is not a guarantee of the actual arrival time.

## 12. Future scope

Possible future improvements include:

- Integrating authorized live train-running and operational data sources.
- Updating predictions as a journey progresses.
- Incorporating weather and other external disruption indicators.
- Expanding the dataset to cover more trains, routes and journey dates.
- Monitoring model performance and retraining with newer historical records.

These are proposed extensions and are not part of the current implementation.

## 13. Data attribution

The raw data used in this project is attributed to:

**rxydenxd — Indian Railways Delay Dataset, Kaggle**  
https://www.kaggle.com/datasets/rxydenxd/indian-railways-delay-dataset

See [`DATA_SOURCES.md`](DATA_SOURCES.md) for the detailed source-file mapping, attribution and licence-verification note.

---

**Project:** Railway Delay Intelligence & Operations Decision System  
**Application entry point:** `app.py`
