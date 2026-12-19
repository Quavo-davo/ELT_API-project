# Weather ELT Pipeline

A small end-to-end ELT project that extracts weather data from the Open-Meteo API, loads it into PostgreSQL, and transforms the raw data using SQL.

## Project Overview

This project demonstrates a simple ELT workflow using Python, PostgreSQL, and SQL.

The pipeline retrieves daily maximum temperature data, stores the raw dataset in PostgreSQL, and creates a transformed table with the appropriate data types.

## Architecture

```text
Open-Meteo API
      |
      v
  Extraction
    Python
      |
      v
   Loading
    Python
      |
      v
  PostgreSQL
  (weather)
      |
      v
 Transformation
     SQL
      |
      v
PostgreSQL
(weather_clean)
```

## Tech Stack

- **Python** – Data extraction and loading.
- **Open-Meteo API** – Weather data source.
- **Pandas** – Handling JSON data and converting it into tabular format.
- **SQLAlchemy** – PostgreSQL database connection and loading.
- **PostgreSQL** – Data storage and SQL transformations.
- **pytest** – Testing extraction and loading functions.
- **terminal/bash** - Running the scripts, tests and maintaining the database.

## Testing

pytest is used to test the extraction and loading functions.

```bash
pytest test/ -v
```

The tests check API extraction, database loading, and the expected database table structure.

## Data Source

Weather data is provided by [Open-Meteo](https://open-meteo.com/).
