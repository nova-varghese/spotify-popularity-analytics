# Spotify Music Popularity Analytics

**Student:** Nova Varghese (499462)

## Project overview

This project explores the following research question:

**What makes a track popular: how it sounds, or who releases it?**

The analysis uses Spotify track, artist and album data to compare the relationship between track popularity and audio features, artist popularity and audience size. It also examines differences across genres, album types and release years.

The project includes data cleaning, exploratory data analysis, custom Python functions, a relational SQLite database and an interactive Streamlit dashboard.

## Dataset

Source: [SpotGen Music Dataset on Kaggle](https://www.kaggle.com/datasets/saurabhshahane/spotgen-music-dataset)

Download and extract the dataset. The project uses only these three CSV files from the `SpotGenTrack/Data Sources/` directory:

- `spotify_tracks.csv`
- `spotify_artists.csv`
- `spotify_albums.csv`

Place these files in `data/raw/` in the project directory. The low-level audio and lyrics datasets are not required.

## Project structure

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
    ├── raw/                     # Downloaded CSV files
    └── processed/               # Generated SQLite databases
```

## Installation and execution order

Run the following steps from the project root directory.

### 1. Create a virtual environment

Open the project folder in VS Code or a terminal. Make sure Python 3 is installed, then create a virtual environment:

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

### 2. Install the dependencies

With the virtual environment activated, run:

```bash
python -m pip install -r requirements.txt
```

### 3. Prepare the raw data

Create the `data/raw/` folder and place the three downloaded CSV files inside it, keeping their original filenames.

### 4. Run the analysis notebook

Open the notebook in VS Code with the Python and Jupyter extensions installed. Select the Python interpreter from the newly created virtual environment using the notebook kernel selector.

Alternatively, launch Jupyter Notebook from the activated environment:

```bash
python -m notebook
```

Open `01_spotify_analysis.ipynb` and run all cells in order. The notebook cleans the raw data, performs the analysis and creates the relational SQLite database at:

```text
data/processed/spotify_database.db
```

The database contains four tables: tracks, artists, albums and track_artists. It must exist before running the dashboard.

### 5. Run the Streamlit dashboard

From the same project root directory, with the virtual environment activated, run:

```bash
python -m streamlit run app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501).

Register an account, then sign in to access the dashboard. The authentication module automatically creates `data/processed/users.db` on first launch. There is no need to create this file manually.

The dashboard provides filters for release year, track popularity, album type and artist genre. The charts and summary metrics update according to the selected filters. Artist and track rankings have separate year controls, while the written interpretations describe the full dataset.

The scripts in the `scripts/` directory are imported by the application and do not need to be executed separately.

## Streamlit Community Cloud

Public dashboard link: https://spotify-popularity-analytics.streamlit.app/

## Main finding

Artist-related characteristics, particularly artist popularity and audience size, show stronger individual correlations with track popularity than the audio features examined. These findings describe associations within the dataset and do not establish causal relationships.

## Submission

The Moodle ZIP contains the project source code, this README and the requirements file. Raw CSV files, generated SQLite databases and the virtual environment are excluded. The source data can be downloaded from the Kaggle link above, and the analysis notebook can regenerate the Spotify database.
