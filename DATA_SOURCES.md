# Data Sources and Attribution

## 1. Primary dataset

**Dataset title:** Indian Railways Delay Dataset  
**Dataset publisher/uploader:** rxydenxd  
**Platform:** Kaggle  
**Dataset URL:** https://www.kaggle.com/datasets/rxydenxd/indian-railways-delay-dataset

The project uses the four source CSV files obtained from this Kaggle dataset:

| File | Role in this project |
|---|---|
| `train_details.csv` | Train-level reference information, such as train number, name and type |
| `station_full_names.csv` | Station-code to station-name reference information |
| `combined_schedule.csv` | Scheduled train-route and station-stop information |
| `combined_delay.csv` | Historical train-delay observations |

These files were used as the raw inputs for data inspection, cleaning, joining, feature preparation and construction of the modelling dataset. The project-specific processed data and model inputs were derived from these source files.

## 2. Attribution and licensing

Please credit the dataset as follows:

> rxydenxd. *Indian Railways Delay Dataset*. Kaggle.  
> https://www.kaggle.com/datasets/rxydenxd/indian-railways-delay-dataset

A downstream dataset card that identifies this Kaggle dataset as its source reports an MIT licence and attributes copyright to rxydenxd. However, the Kaggle dataset page is the primary place to confirm the licence applicable to the downloaded files. Before publicly redistributing the raw CSV files or publishing this project, check the licence displayed on the original Kaggle page and follow its terms. Retain any required copyright and licence notices.

**Important:** This project attributes the raw files to the Kaggle dataset above. It does not claim that the project team collected the underlying railway records, that the files are an official Indian Railways publication, or that the original collection method has been independently verified.

## 3. How the data is used

The source files support the following project workflow:

1. Inspect and validate the raw train, station, schedule and delay records.
2. Clean and standardize train identifiers, station identifiers and relevant fields.
3. Combine the reference, schedule and historical delay information.
4. Prepare the project-specific processed dataset and modelling features.
5. Train and evaluate the railway delay prediction model.
6. Package the preprocessing and trained estimator for use by the Streamlit application.

The model's predictions are estimates based on historical patterns in the prepared dataset. The current implementation does not retrieve live train-running information from a railway API.

## 4. Reproducibility note

The raw data files are not recreated by this document. Obtain them from the original Kaggle dataset page, subject to Kaggle access requirements and the dataset's licence. The project folder should preserve the original filenames or clearly document any renamed files.

## 5. References

1. rxydenxd, *Indian Railways Delay Dataset*, Kaggle:  
   https://www.kaggle.com/datasets/rxydenxd/indian-railways-delay-dataset

2. pjay-in, *indian-railways-delays*, Hugging Face Datasets (downstream dataset card referencing the Kaggle dataset and reporting its MIT licence):  
   https://huggingface.co/datasets/pjay-in/indian-railways-delays

---

*Last reviewed: 7 November 2026*
