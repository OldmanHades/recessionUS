# US Recession Probability Analysis

This repository contains a small recession-risk analysis for the United States, combining macroeconomic indicators, credit-spread data, news sentiment, and a generated recession probability time series.

![US Recession Probability Chart](recession_probability_chart.png)

## Contents

- `recession_probability.csv` - Combined monthly recession probability model output.
- `recession_probability_chart.png` - Generated chart of modeled recession probability over time.
- `recession_analysis.md` - Short write-up describing the chart and recession shading.
- `generate_chart.py` - Python script used to regenerate the chart from `recession_probability.csv`.
- `macro_indicators.csv` - Macro indicator source data used in the analysis.
- `macro_news_sentiment.csv` - News sentiment data related to recession risk.
- `yield_curve.csv` - Yield curve indicators and inversion data.
- `credit_spreads.csv` - Credit spread indicators.
- `gdp_growth.csv` - GDP growth data.

## Regenerating the Chart

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Run the chart script from the repository root:

```bash
python generate_chart.py
```

The script reads `recession_probability.csv` and writes `recession_probability_chart.png`.

## Notes

The chart plots the `recession_probability` factor from 2000 onward. Gray shaded regions represent historical NBER-defined recessions where those markers are available in the dataset.
