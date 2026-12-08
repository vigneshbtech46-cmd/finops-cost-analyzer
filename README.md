
# Azure FinOps Cost Analyzer

A Python project that analyzes a cloud billing export and produces
cost summaries and review reports.

## Features
- Total spend calculation
- Cost breakdown by service
- Daily cost trends
- Configurable high-cost review threshold
- CSV report generation

## Technology
Python, Pandas, CSV

## Run locally

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python src/analyze_costs.py --input data/sample_billing.csv --output reports
```

Use a different review threshold:

```bash
python src/analyze_costs.py --threshold 50
```

## Output
- `service_summary.csv`
- `daily_summary.csv`
- `cost_review.csv`

## Architecture

Billing CSV → Python / Pandas → Validation and aggregation
→ Cost reports

## Important notes
The included billing data is synthetic and is not actual Azure
customer billing information. A high-cost flag is a prompt for
human review, not proof of waste or guaranteed savings.

## Possible enhancements
- Azure Cost Management export integration
- Forecasting
- Anomaly detection
- Interactive dashboard
- Budget alerts
