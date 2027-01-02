# Spotify Music Popularity Analytics

**Student:** Nova Varghese (499462)

## Project overview

This project explores the following research question:

**What makes a track popular: how it sounds, or who releases it?**

The analysis uses Spotify track, artist and album data to compare the relationship between track popularity and audio features, artist popularity and audience size. It also examines differences across genres, album types and release years.

The project includes data cleaning, exploratory data analysis, custom Python functions, a relational SQLite database and an interactive Streamlit dashboard.

## Dataset

Source: [SpotGen Music Dataset on Kaggle](https://www.kaggle.com/datasets/saurabhshahane/spotgen-music-dataset)

The project uses only these three CSV files from the `SpotGenTrack/Data Sources/` directory of the downloaded dataset:

- `spotify_tracks.csv`
- `spotify_artists.csv`
- `spotify_albums.csv`

The low-level audio and lyrics datasets are not required. Follow the data preparation instructions below to download and place the files in the correct folder.

## Project structure

The submitted ZIP contains the source files shown below. The `data/` folders and data files are not included in the submission and will be created during the setup steps.

```text
spotify-popularity/
├── 01_spotify_analysis.ipynb
├── app.py
├── README.md
├── requirements.txt
├── scripts/
│   ├── auth.py
│   ├── custom_functions.py
│   ├── data_loader.py
│   ├── interpretations.py
│   └── plots.py
└── data/
    ├── raw/                     # Create and place downloaded CSV files here
    └── processed/               # Generated SQLite databases
```

## File descriptions

- `01_spotify_analysis.ipynb` - Main notebook containing data cleaning, exploratory data analysis, custom logic, SQL database creation, queries and conclusions.
- `app.py` - Interactive Streamlit dashboard.
- `scripts/auth.py` - Handles user registration, login, password hashing and logout.
- `scripts/custom_functions.py` - Contains functions for classifying track popularity and artist audience size.
- `scripts/data_loader.py` - Loads data from SQLite and executes SQL ranking queries.
- `scripts/interpretations.py` - Contains written interpretations of the analysis results.
- `scripts/plots.py` - Contains reusable Matplotlib and Seaborn visualization functions.
- `requirements.txt` - Lists the Python packages required to run the project.
- `README.md` - Provides project information, dataset source and execution instructions.

## Installation and execution order

### 1. Extract the project ZIP

Extract `Varghese_Nova_499462_Project.zip` into a folder of your choice. Open that folder in VS Code or a terminal. The project root is the folder containing `app.py`, `requirements.txt` and `01_spotify_analysis.ipynb`.

Run all terminal commands from this folder, not from inside the `scripts/` directory.

### 2. Create a virtual environment

Make sure Python 3 is installed (Python 3.12 is recommended, matching the notebook's Python version). Create a virtual environment:

```bash
python -m venv venv
```

Activate it before installing dependencies or running the project.

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```
**Important:** Before installing the dependencies, make sure `(venv)` 
appears at the beginning of the terminal prompt. Otherwise, the packages 
may be installed in the global Python environment instead of the 
project's virtual environment.

### 3. Install the dependencies

With the virtual environment activated, run:

```bash
python -m pip install -r requirements.txt
```

### 4. Create the data folders and download the dataset

Create the following folders inside the project root:

- `data/`
- `data/raw/`
- `data/processed/`

Next:

1. Download the [SpotGen Music Dataset from Kaggle](https://www.kaggle.com/datasets/saurabhshahane/spotgen-music-dataset).
2. Extract the downloaded ZIP archive.
3. Open its `SpotGenTrack/Data Sources/` folder. This project uses only the three CSV files from the `Data Sources/` folder. The `Features Extracted/` folder contains additional low-level audio and lyrics data that is not used in this project and can be ignored.
4. Copy `spotify_tracks.csv`, `spotify_artists.csv` and `spotify_albums.csv` directly into your project's `data/raw/` folder. Keep the original filenames.

Before running the notebook, the data folder should look like this:

```text
data/
├── raw/
│   ├── spotify_tracks.csv
│   ├── spotify_artists.csv
│   └── spotify_albums.csv
└── processed/                 # Empty at this stage
```

Do not copy the full extracted dataset directory into `data/raw/`. Only the three CSV files are needed. The processed folder should be empty for a fresh setup; the notebook also creates it automatically if it does not exist.

### 5. Run the analysis notebook

Open the notebook in VS Code with the Python and Jupyter extensions installed. Select the Python interpreter from the newly created virtual environment using the notebook kernel selector.

Alternatively, launch Jupyter Notebook from the activated environment:

```bash
python -m notebook
```

Open `01_spotify_analysis.ipynb` from the project root and select **Run All** to execute all cells in order. Wait until the notebook finishes without errors. The notebook cleans the raw data, performs the analysis and creates the relational SQLite database at:

```text
data/processed/spotify_database.db
```

The database contains four tables: tracks, artists, albums and track_artists. Check that `spotify_database.db` now exists in `data/processed/` before proceeding. There is no need to create the database manually.

### 6. Run the Streamlit dashboard

From the same project root directory, with the virtual environment activated, run:

```bash
python -m streamlit run app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501).

Register an account, then sign in to access the dashboard. The authentication module automatically creates `data/processed/users.db` on first launch. There is no need to create this file manually.

After launching the application, the processed folder should contain:

```text
data/processed/
├── spotify_database.db
└── users.db
```

The first database stores the cleaned Spotify data; the second stores registered user accounts.

The dashboard provides filters for release year, track popularity, album type and artist genre. The charts and summary metrics update according to the selected filters. Artist and track rankings have separate year controls, while the written interpretations describe the full dataset.

The scripts in the `scripts/` directory are imported by the application and do not need to be executed separately.

## Streamlit Community Cloud

Public dashboard link: https://spotify-popularity-analytics.streamlit.app/

The deployed dashboard can be accessed directly without completing the local setup. Register an account and sign in to explore the dashboard. The steps above are for reproducing the analysis and running the application locally.
