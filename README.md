# Trader Performance vs Market Sentiment (Hyperliquid)

## Overview
This project analyzes how Bitcoin Fear/Greed sentiment relates to trader behavior and realized performance on Hyperliquid.
Outputs include daily-aligned metrics, segment analysis, and strategy rules of thumb.

## Repo Structure
- data/raw: raw inputs (download links in data/raw/README.md)
- data/processed: cleaned datasets + engineered metrics
- notebooks: analysis notebooks (run in order)
- src: helper scripts (validation + run_all)
- reports/figures: saved charts
- reports/report: summary tables + 1-page write-up (summary.md)

## Setup
Python 3.10+ recommended (3.11 preferred).

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name primetrade-ds --display-name "Python (primetrade-ds)"
"# market-sentiment-trader-behavior" 
