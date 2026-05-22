# Web Scraping & Time Series Data Storage Project

A modular Python pipeline for collecting numerical web data from multiple sources, storing observations as time series, and automating daily data collection.

---

# Project Overview

The objective of this project was to develop an automated and reproducible web scraping pipeline capable of collecting numerical information from multiple online sources and storing the observations over time for future analysis.

Instead of manually checking websites every day, the system automates the collection process and saves the extracted information in a structured format suitable for **time series analysis**.

The project collects data from three different domains:

- **Cryptocurrency market data** → CoinGecko
- **Financial market data** → Yahoo Finance
- **Health statistics** → Worldometers

The collected observations are automatically stored, timestamped, logged and prepared for future analysis and visualization.

---

# Project Goals

The main goals of the project are:

- Automate repetitive web data collection
- Store historical observations over time
- Create reusable and reproducible datasets
- Implement a modular project structure
- Enable future time series analysis
- Demonstrate software engineering best practices in Python

---

# Project Structure

The project follows a modular architecture, where each component has a specific responsibility.

```text
web_scraping_prod/
│
├── main.py
├── requirements.txt
├── README.md
│
├── config/
│   └── Web_Sources.csv
│
├── data/
│   └── web_scraping_data.h5
│
├── logs/
│   └── scraper.log
│
├── notebooks/
│   └── web_scraping_project.ipynb
│
├── report/
│   └── web_scraping_project.html
│
└── src/
    ├── config_loader.py
    ├── logger.py
    ├── scheduler.py
    ├── scraper_coingecko.py
    ├── scraper_yahoo.py
    ├── scraper_worldometers.py
    └── storage.py

# Project Architecture

The pipeline follows a simple but modular workflow:

```text
Web Sources
     ↓
Individual Scrapers
     ↓
main.py
     ↓
storage.py
     ↓
HDF5 File
     ↓
Time Series Dataset
```

Each scraper is responsible only for:

1. collecting data;
2. formatting the output;
3. returning a structured dictionary.

Data storage is handled separately through a dedicated storage module.

This separation improves:

- readability
- maintainability
- debugging
- scalability
- reproducibility

---

# Selected Data Sources

Three different sources were selected to ensure diversity in the collected numerical information.

## 1. CoinGecko

**Category:** Cryptocurrency Market Data

CoinGecko was selected to collect Bitcoin-related market information using its public API.

### Extracted Variables

- Bitcoin price (USD)
- Market capitalization
- 24-hour trading volume

### Why CoinGecko?

CoinGecko provides structured API access, making data extraction highly reproducible and more reliable than scraping dynamic webpages.

### Example Output

```python
{
    "source": "CoinGecko",
    "timestamp": "2026-05-17T12:20:53",
    "bitcoin_price_usd": 78475,
    "bitcoin_market_cap": 1571397390149,
    "bitcoin_volume_24h": 20962489519
}
```

---

## 2. Yahoo Finance

**Category:** Financial Market Data

Yahoo Finance was selected to collect stock market information.

The project uses:

```python
yfinance
```

to retrieve financial information for:

```text
AAPL (Apple Inc.)
```

### Extracted Variables

- Opening price
- Highest price
- Lowest price
- Closing price
- Trading volume

### Why Yahoo Finance?

Yahoo Finance provides easily accessible historical and near real-time financial data, making it suitable for monitoring temporal market changes.

### Example Output

```python
{
    "source": "Yahoo Finance",
    "timestamp": "2026-05-17T12:20:54",
    "ticker": "AAPL",
    "open_price": 212.4,
    "high_price": 214.1,
    "low_price": 211.8,
    "close_price": 213.2,
    "volume": 43125211
}
```

### Limitation

Stock markets are closed during weekends and holidays.

Therefore, observations collected outside trading periods may correspond to the most recent available trading day.

---

## 3. Worldometers

**Category:** Health Statistics

Initially, **Weather Underground** was considered as a weather data source.

However, due to dynamic webpage rendering and unreliable static HTML access, scraping became inconsistent.

For this reason, the project shifted to:

```text
Worldometers
```

which provides structured tabular data suitable for reproducible scraping.

### Extracted Variables

- Total COVID-19 cases
- Total deaths
- Total recovered cases
- Active cases

The scraper extracts values from the aggregated:

```text
World
```

row.

### Example Output

```python
{
    "source": "Worldometers",
    "timestamp": "2026-05-17T12:20:55",
    "total_cases": 704753890,
    "total_deaths": 7010681,
    "total_recovered": 675619811,
    "active_cases": 22093498
}
```

### Why Worldometers?

Worldometers provides structured HTML tables that are significantly easier to scrape than dynamic websites.

The scraper was also implemented with retry logic to improve robustness and handle temporary request failures.

---

# Configuration System

The project uses an external CSV configuration file:

```text
config/Web_Sources.csv
```

The purpose of this file is to centralize metadata regarding the selected web sources.

Instead of hardcoding source information directly inside the scrapers, URLs and metadata are stored externally.

### CSV Columns

| Column | Description |
|----------|-------------|
| source_name | Name of the source |
| category | Source category |
| url | Website/API endpoint |
| data_to_extract | Variables collected |
| update_frequency | Expected update frequency |
| notes | Technical description |

### Why Use a Configuration File?

Using a configuration file improves:

- flexibility
- maintainability
- scalability
- reproducibility

New sources can be added without significantly changing the project structure.

---

# Scraper Design

All scrapers follow the same design principles.

The general scraper workflow is:

1. Load source configuration;
2. Send request or retrieve data;
3. Extract numerical information;
4. Generate timestamp;
5. Return a structured dictionary.

If scraping fails:

```python
None
```

is returned.

This prevents the entire pipeline from crashing if one source temporarily becomes unavailable.

The design decision was intentional:

```text
Scrapers → collect data
Storage → save data
main.py → orchestrate execution
```

This separation keeps the project modular and easier to maintain.

---

# Data Storage

Collected observations are stored in:

```text
data/web_scraping_data.h5
```

using the **HDF5 format**.

Storage logic is implemented in:

```text
src/storage.py
```

## Why HDF5?

HDF5 was selected because it:

- supports large datasets;
- enables append operations;
- is optimized for numerical data;
- supports hierarchical organization;
- is efficient for time series storage;
- scales better than CSV files.

Instead of overwriting previous observations, new records are appended to the file.

This creates historical datasets over time.

---

## HDF5 Structure

Each source is stored under an independent key:

```text
/coingecko
/yahoo_finance
/worldometers
```

Example structure:

```text
web_scraping_data.h5
│
├── /coingecko
├── /yahoo_finance
└── /worldometers
```

This structure allows different sources to remain separated while being stored in a single file.

---

# Timestamping

Every observation receives a timestamp generated using:

```python
datetime.now().isoformat()
```

This timestamp indicates exactly when the observation was collected.

Timestamping is essential because the project is designed to generate:

```text
Time Series Data
```

Over multiple executions, the system gradually builds historical datasets.

---

# Logging System

A structured logging system was implemented to monitor execution.

Logger configuration is handled in:

```text
src/logger.py
```

Logs are stored in:

```text
logs/scraper.log
```

while also being displayed in the terminal.

### Example Log

```text
2026-05-17 12:20:53 [INFO] WEB SCRAPING PIPELINE STARTED
2026-05-17 12:20:53 [INFO] CoinGecko scraper started.
2026-05-17 12:20:53 [INFO] CoinGecko request successful.
2026-05-17 12:20:54 [INFO] Yahoo Finance scraping completed.
2026-05-17 12:20:55 [INFO] Worldometers scraping completed.
2026-05-17 12:20:55 [INFO] WEB SCRAPING PIPELINE FINISHED
```

### Why Logging?

Logging improves:

- monitoring
- debugging
- reproducibility
- transparency

Instead of relying only on:

```python
print()
```

the project stores execution history for later inspection.

---

# Main Pipeline

The file:

```text
main.py
```

acts as the orchestrator of the project.

Its responsibilities are:

1. Running all scrapers;
2. Collecting results;
3. Validating outputs;
4. Saving valid observations;
5. Logging execution.

Pipeline flow:

```text
main.py
   ↓
CoinGecko Scraper
Yahoo Finance Scraper
Worldometers Scraper
   ↓
storage.py
   ↓
web_scraping_data.h5
```

The pipeline continues even if one scraper temporarily fails.

This improves robustness.

---

# Daily Automation

The project includes a scheduler:

```text
src/scheduler.py
```

using:

```python
schedule
```

The pipeline runs automatically every day at:

```text
09:00
```

### Run Scheduler

```bash
python -m src.scheduler
```

The scheduler remains active until manually interrupted.

This enables automatic daily data collection and time-series generation.

---

# Challenges and Limitations

Several challenges emerged during development.

### Dynamic Websites

Some websites load content dynamically using JavaScript, making static scraping difficult.

This occurred with **Weather Underground**, which had to be replaced.

### Financial Market Availability

Yahoo Finance data depends on market opening times.

Weekend observations may reflect the most recent trading session.

### Scheduler Dependency

The scheduler requires the terminal to remain open.

In a production environment, systems such as:

- Windows Task Scheduler
- Cron Jobs
- Cloud Scheduling

would be preferable.

---

# Future Improvements

Potential future improvements include:

- Additional data sources;
- More stock tickers;
- More cryptocurrencies;
- Automated data validation;
- Email alerts for failed scrapers;
- Cloud deployment;
- Predictive time-series modelling.

---

# Conclusion

This project successfully implements a modular web scraping pipeline capable of collecting, storing and monitoring numerical information over time.

The final solution combines:

- automated web scraping;
- modular architecture;
- structured logging;
- HDF5 time-series storage;
- daily scheduling;
- reproducible execution.

The resulting system provides a scalable foundation for future time-series analysis while demonstrating practical data engineering and web scraping skills using Python.





# Reopening the Project in VS Code

If the project is closed, follow the steps below to reopen it with the correct Conda environment and PowerShell configuration.

---

## 1. Open Visual Studio Code

Start Visual Studio Code normally.

---

## 2. Open the Project Folder

Go to:

```text
File → Open Folder
```

and select:

```text
C:\Users\nrebe\OneDrive\web_scraping_prod
```

Alternatively, the project can be opened directly from PowerShell using:

```bash
code C:\Users\nrebe\OneDrive\web_scraping_prod
```

---

## 3. Select the Correct Python Environment

Open the command palette:

```text
Ctrl + Shift + P
```

Search for:

```text
Python: Select Interpreter
```

Then select the project environment:

```text
Python 3.11.15 (web_scraping)
~\anaconda3\anaconda novo\Nova pasta\envs\web_scraping\python.exe
```

This ensures that the project runs inside the correct Conda environment with all required dependencies installed.

---

## 4. Open a New Terminal

Open a terminal in VS Code:

```text
Terminal → New Terminal
```

or use the shortcut:

```text
Ctrl + `
```

(Backtick key)

---

## 5. Activate the Conda Environment (If Necessary)

Sometimes VS Code activates the environment automatically.

If the terminal shows:

```powershell
PS C:\Users\nrebe\OneDrive\web_scraping_prod>
```

activate the environment manually:

```powershell
conda activate web_scraping
```

The terminal should then change to:

```powershell
(web_scraping) PS C:\Users\nrebe\OneDrive\web_scraping_prod>
```

This confirms that the correct environment is active.

---

## 6. Verify the Python Version

To confirm that the correct Python environment is being used, run:

```bash
python --version
```

Expected output:

```text
Python 3.11.15
```

---

## 7. Test the Project

Run the main pipeline:

```bash
python main.py
```

If the scrapers execute successfully, the environment and project configuration were restored correctly.

Example output:

```text
WEB SCRAPING PIPELINE STARTED
CoinGecko scraper started.
Yahoo Finance scraper started.
Worldometers scraper started.
...
WEB SCRAPING PIPELINE FINISHED
```

---

## Automatic Environment Activation

In most cases, once the correct interpreter has been selected, VS Code automatically activates the Conda environment whenever a new terminal is opened.

If this stops working:

1. Open:

```text
Ctrl + Shift + P
```

2. Search:

```text
Python: Select Interpreter
```

3. Select:

```text
Python 3.11.15 (web_scraping)
```

The automatic activation should start working again.