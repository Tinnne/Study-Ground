import marimo

__generated_with = "0.23.16"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    # Data Engineering with Python: ETL Pipeline
    """)


@app.cell
def _(mo):
    mo.md(r"""
    FreeCodeCamp: [Link](https://www.freecodecamp.org/news/the-etl-pipeline-handbook-how-to-build-a-production-grade-pipeline-in-python/) \
    Kaggle: [Link](https://www.kaggle.com/code/grimespoint/data-engineering-with-python-etl-pipeline)
    """)


@app.cell
def _(mo):
    mo.md(r"""
    ## Import Libraries
    """)


@app.cell
def _():
    import json
    import os
    import random
    from dataclasses import dataclass, field
    from datetime import date, timedelta
    from pathlib import Path

    import numpy as np
    import pandas as pd
    import requests

    pd.set_option("display.max_columns", None)
    pd.set_option("display.max_colwidth", None)

    print("All imports successful")
    print(f"Pandas version: {pd.__version__}")
    print(f"Numpy version: {np.__version__}")
    return (
        Path,
        dataclass,
        date,
        field,
        json,
        os,
        pd,
        random,
        requests,
        timedelta,
    )


@app.cell
def _(mo):
    mo.md(r"""
    ## Create Module Classes
    """)


@app.cell
def _(Path, dataclass, field):
    @dataclass
    class APIConfig:
        """API configuration for HubEau data fetching."""

        use_mock: bool = True
        base_url: str = "https://hubeau.eaufrance.fr/api/v2/hydrometrie/obs_elab"
        metric: str = "HIXnJ"
        max_per_page: int = 20000
        timeout_seconds: int = 60

        def __post_init__(self):
            """Validate configuration after initialization."""
            if self.max_per_page <= 0:
                raise ValueError("max_per_page must be positive")
            if self.timeout_seconds <= 0:
                raise ValueError("timeout_seconds must be positive")

    @dataclass
    class StationConfig:
        """Station monitoring configuration."""

        codes: list[str] = field(
            default_factory=lambda: [
                "F700000109",
                "F700000110",
                "F700000111",
                "F700000102",
                "F700000103",
            ]
        )
        flood_threshold_mm: int = 6000
        earliest_date: str = "1900-01-01"

    @dataclass
    class KaggleConfig:
        """Kaggle dataset publishing configuration."""

        dataset_slug: str = "grimespoint/paris-flood-dataset"
        input_csv: str = "/kaggle/input/datasets/{slug}/paris_flood_dataset.csv"
        output_dir: Path = field(
            default_factory=lambda: Path("kaggle/working/kaggle_dataset")
        )
        mock_output_dir: Path = field(default_factory=lambda: Path("mock_output"))
        output_filename: str = "paris_flood_dataset.csv"
        mock_output_filename: str = "mock_flood_dataset.csv"
        metadata_filename: str = "dataset-metadata.json"

        # Metadata
        title: str = "Paris flood dataset"
        keywords: list = field(
            default_factory=lambda: [
                "tabular",
                "weather and climate",
                "environment",
                "europe",
                "time series analysis",
            ]
        )
        geospatial_coverage: str = "Paris, France"
        update_frequency: str = "Weekly"
        license_name: str = "CC0-1.0"

        # Computed fields (set in __post_init__)
        output_csv_path: Path = field(init=False)
        metadata_path: Path = field(init=False)

        def __post_init__(self):
            """Compute derived paths after initialization."""
            self.input_csv = self.input_csv.format(slug=self.dataset_slug)
            self.output_csv_path = self.output_dir / self.output_filename
            self.metadata_path = self.output_dir / self.metadata_filename
            self.mock_output_filename = self.mock_output_dir / self.mock_output_filename

    API_CONFIG = APIConfig()
    STATION_CONFIG = StationConfig()
    KAGGLE_CONFIG = KaggleConfig()

    print("Configurations initialized")
    print(f"  - Monitoring {len(STATION_CONFIG.codes)} stations")
    print(f"  - Flood alert at: {STATION_CONFIG.flood_threshold_mm}mm")
    print(f"  - Publishing to: kaggle.com/{KAGGLE_CONFIG.dataset_slug}")
    return API_CONFIG, KAGGLE_CONFIG, STATION_CONFIG


@app.cell
def _(API_CONFIG, KAGGLE_CONFIG, STATION_CONFIG):
    print("=== API_CONFIG ===")
    print(API_CONFIG)
    print()
    print("=== STATION_CONFIG ===")
    print(STATION_CONFIG)
    print()
    print("=== KAGGLE_CONFIG (key paths) ===")
    print(f"  input_csv       : {KAGGLE_CONFIG.input_csv}")
    print(f"  output_csv_path : {KAGGLE_CONFIG.output_csv_path}")
    print(f"  metadata_path   : {KAGGLE_CONFIG.metadata_path}")


@app.cell
def _(mo):
    mo.md(r"""
    ## Extraction Step
    """)


@app.cell
def _(mo):
    mo.md(r"""
    ### Graceful File Loading
    """)


@app.cell
def _(os, pd):
    def load_csv(path: str) -> pd.DataFrame:
        """Load CSV file or return empty DataFrame if file does not exist.

        Args:
            path (str): Full path to the CSV file.

        Returns:
            pd.Dataframe: Loaded data, or empty DataFrame if file not found.

        Raises:
            pd.errors.ParserError: If the CSV is malformed
        """
        if os.path.exists(path):
            return pd.read_csv(path, low_memory=False, parse_dates=True, delimiter=",")
        return pd.DataFrame()

    return (load_csv,)


@app.cell
def _(load_csv):
    df_missing = load_csv("does_not_exists.csv")
    df_missing


@app.cell
def _(mo):
    mo.md(r"""
    ### Incremental Update Logic
    """)


@app.cell
def _(STATION_CONFIG, date, pd, timedelta):
    def determine_update_range(existing: pd.DataFrame) -> tuple[bool, str | None]:
        """Determine whether an update is needed and from what date.

        Logic:
        1. Check if existing data covers yesterday's date
        2. If yes -> no update needed
        3. If no -> start fetching from day after last data

        Why only update to yesterday?
        - Today's data may not be finalized yet
        - Conservative approach (avoid incomplete data)

        Args:
            existing: Existing dataset (any schema)

        Returns:
            Tuple[should_update, start_date]
            - should_update: False if current, True if update needed
            - start_date: ISO date string to fetch from, None if no update
        """

        if existing.empty:
            print("No existing data found. Will fetch all data from earliest date.")
            return True, STATION_CONFIG.earliest_date

        if "date_obs_elab" in existing.columns:
            record_colname = "date_obs_elab"
        elif "record_date" in existing.columns:
            record_colname = "record_date"
        else:
            raise KeyError(
                "Missing date column: expected 'date_obs_elab' or 'record_date'"
            )

        s = pd.to_datetime(existing[record_colname], errors="coerce")
        last_day = s.max().date()

        yesterday = date.today() - timedelta(days=1)

        print(f"Last day in dataset: {last_day}")
        print(f"Yesterday: {yesterday}")

        if last_day >= yesterday:
            print("\nDataset already covers yesterday or later. No update needed.")
            return False, None

        next_day = last_day + pd.Timedelta(days=1)
        print(f"\nWill retrieve data starting from: {next_day}")

        return True, next_day.isoformat()

    return (determine_update_range,)


@app.cell
def _(date, determine_update_range, pd, timedelta):
    # Test 1: No existing data
    print("=== Test 1: No existing data ===")
    should_update, start_date = determine_update_range(pd.DataFrame())
    print(f"Should update: {should_update}, Start from: {start_date}\n")

    # Test 2: Old existing data
    print("=== Test 2: Old existing data (Jan 10-15) ===")
    old_data = pd.DataFrame(
        {
            "date_obs_elab": pd.date_range("2026-01-10", periods=6),
            "code_station": ["F700000109"] * 6,
            "resultat_obs_elab": [5800.0] * 6,
        }
    )
    should_update, start_date = determine_update_range(old_data)
    print(f"Should update: {should_update}, Start from: {start_date}\n")

    # Test 3: Recent existing data (covers yesterday)
    print("=== Test 3: Recent data (covers yesterday) ===")
    yesterday = date.today() - timedelta(days=1)
    recent_data = pd.DataFrame(
        {
            "date_obs_elab": pd.date_range(yesterday - timedelta(days=5), yesterday),
            "code_station": ["F700000109"] * 6,
            "resultat_obs_elab": [5800.0] * 6,
        }
    )
    should_update, start_date = determine_update_range(recent_data)
    print(f"Should update: {should_update}, Start from: {start_date}")


@app.cell
def _(mo):
    mo.md(r"""
    ### Simulating API Fetching
    """)


@app.cell
def _(pd, random, timedelta):
    def generate_mock_api_data(
        station_code: str, start_date: str, num_days: int = 10
    ) -> list[dict]:
        """Generate realistic mock API data for demonstration.

        Simulates what HubEau API would return: list of observation dicts.

        Args:
            station_code: Station ID (e.g., 'F700000109')
            start_date: Start date (ISO format)
            num_days: How many days of data to generate

        Returns:
            List of observation dictionaries (API format)
        """

        start = pd.to_datetime(start_date).date()
        records = []

        validation_statuses = ["Donnée validée", "Donnée brute", "Donnée pré-validée"]
        qualities = ["Bonne", "Non qualifiée", "Douteuse"]
        methods = ["Mesurée", "Calculée", "Expertisée"]

        for i in range(num_days):
            obs_date = start + timedelta(days=i)

            # Simulate realistic water levels (with some variation)
            base_level = 5500 + int(station_code[-2:])  # Varies by station
            noise = random.randint(-200, 200)
            water_level = base_level + noise

            record = {
                "code_site": "mock_" + station_code[1:],
                "code_station": "mock_" + station_code,
                "date_obs_elab": obs_date.isoformat(),
                "resultat_obs_elab": water_level,
                "date_prod": (obs_date + timedelta(days=1)).isoformat(),
                "code_statut": "1",
                "libelle_statut": random.choice(validation_statuses),
                "code_methode": "1",
                "libelle_methode": random.choice(methods),
                "code_qualification": "1",
                "libelle_qualification": random.choice(qualities),
                "longitude": 2.3522 + random.uniform(-0.01, 0.01),
                "latitude": 48.8566 + random.uniform(-0.01, 0.01),
                "grandeur_hydro_elab": "mock_HIXnJ",
            }
            records.append(record)

        return records

    return (generate_mock_api_data,)


@app.cell
def _(generate_mock_api_data, json):
    mock_api_response = generate_mock_api_data("F700000109", "2026-01-15", num_days=5)

    print(f"Generated {len(mock_api_response)} mock API records")
    print("\nSample record:")
    print(json.dumps(mock_api_response[0], indent=2))


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Fetching Data
    """)


@app.cell
def _(API_CONFIG, date, generate_mock_api_data, pd, requests, timedelta):
    def fetch_single_station_data(
        station_code: str, start_date: str, use_mock: bool = True
    ) -> pd.DataFrame:
        """Fetch all hydrometric data for a single station from mock API (default)  or from the real endprint.

        In production (cursor based pagination strategy):
        - Fetches max_per_page records per request
        - Continues untuk no new data or yesterday's date reached - If the last row's date < yesterday -> advance cursor -> fetch next page
        - Stop when: no data returned | last date >= yesterday | page was not full
        - Handles network errors gracefully

        NOTE: uses mock data for safety and simplicity

        Args:
            station_code: station code (e.g., 'F700000109')
            start_date: start date for retriaval (ISO format)
            use_mock: If True, use mock data instead of real API

        Returns:
            DataFrame with raw API data (not yet processed)
        """
        if use_mock:
            data = generate_mock_api_data(station_code, start_date, num_days=7)
            page_df = pd.DataFrame(data)
            page_df["date_obs_elab"] = pd.to_datetime(
                page_df["date_obs_elab"], errors="coerce"
            ).dt.normalize()
            return page_df

        else:
            session = requests.Session()
        frames = []
        cursor = start_date

        while True:
            params = {
                "code_entite": station_code,
                "grandeur_hydro_elab": API_CONFIG.metric,
                "date_debut_obs_elab": cursor,
                "size": API_CONFIG.max_per_page,
            }

            try:
                response = session.get(
                    API_CONFIG.base_url,
                    params=params,
                    timeout=API_CONFIG.timeout_seconds,
                )
                response.raise_for_status()
            except requests.RequestException as e:
                print(f"Error fetching data for station {station_code}: {e}")
                break

            data = response.json().get("data", [])
            if not data:
                break

            page_df = pd.DataFrame(data)
            page_df["date_obs_elab"] = pd.to_datetime(
                page_df["date_obs_elab"], errors="coerce"
            ).dt.normalize()
            frames.append(page_df)

            last_page_date = page_df["date_obs_elab"].max()
            yesterday = date.today() - timedelta(days=1)

            if pd.isna(last_page_date) or last_page_date.date() >= yesterday:
                break

            cursor = (last_page_date + pd.Timedelta(days=1)).strftime("%Y-%m-%d")

            if len(data) < API_CONFIG.max_per_page:
                break

            if frames:
                return pd.concat(frames, ignore_index=True)
            return pd.DataFrame()

    return (fetch_single_station_data,)


@app.cell
def _(STATION_CONFIG, fetch_single_station_data, pd):
    def fetch_all_data(start_date: str, use_mock: bool = True) -> pd.DataFrame:
        """Orchestrator: Fetch data for all configured stations.

        This is the high level "Extract" step in our ETL pipeline.

        Args:
            start_date: start date for retriaval
            use_mock: use mock data or real API

        Returns:
            merged_historical_and_new DataFrame from all stations
        """
        frames = []

        for station_code in STATION_CONFIG.codes:
            print(f"Fetching data for station {station_code}...")
            df_station = fetch_single_station_data(station_code, start_date, use_mock)

            if not df_station.empty:
                print(f"  Got {len(df_station)} records")
                frames.append(df_station)
            else:
                print("  (no data)")

        if frames:
            return pd.concat(frames, ignore_index=True)
        return pd.DataFrame()

    return (fetch_all_data,)


@app.cell
def _(fetch_all_data):
    raw_data = fetch_all_data("2026-01-15", True)

    print(f"\nTotal raw records fetched: {len(raw_data)}")
    print("\nFirst few rows (API schema):")
    print(raw_data[["code_station", "date_obs_elab", "resultat_obs_elab"]].head())


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Transform Step
    """)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
