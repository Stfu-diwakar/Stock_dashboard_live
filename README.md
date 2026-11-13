# MarketPulse — Real-Time Stock Dashboard

An interactive stock-market dashboard built with **Python, Streamlit, yFinance, Pandas and Plotly**. Explore recent market prices, compare selected tickers, inspect historical data and switch between dark and light themes.

<p align="center">
  <a href="https://stockdashboardlive.streamlit.app/"><strong>Open Live Dashboard →</strong></a>
</p>

---

## Overview

MarketPulse turns market data into a clean, easy-to-explore workspace. The dashboard combines key price metrics with interactive charts and a downloadable historical-data view.

## Features

- **Stock lookup:** Search using ticker symbols such as AAPL, MSFT, NVDA or TSLA.
- **Market metrics:** Review the latest available price, price change, session high and volume.
- **Interactive charts:** Switch between line and candlestick visualizations.
- **Moving average:** View a 20-period moving average as a trend reference.
- **Stock comparison:** Add other supported tickers to the chart.
- **Historical data:** Inspect recent observations and export them to CSV.
- **Theme control:** Choose a dark or light appearance.
- **Data refresh:** Manually refresh cached market data.

## Preview

Launch the application to explore the dashboard:

**[stockdashboardlive.streamlit.app](https://stockdashboardlive.streamlit.app/)**

## Tech stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web app and interface |
| yFinance | Market data retrieval |
| Pandas | Data handling and calculations |
| Plotly | Interactive financial charts |

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/Stfu-diwakar/Stock_dashboard_live.git
cd Stock_dashboard_live
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Start the dashboard

```bash
streamlit run streamlit_app.py
```

The app will open in your browser at the local Streamlit address.

## Project structure

```text
Stock_dashboard_live/
├── streamlit_app.py   # Streamlit dashboard
├── requirements.txt   # Python dependencies
├── README.md          # Project documentation
└── LICENSE
```

## About

MarketPulse is a learning and portfolio project by **Diwakar Jha**, an MCA (AI & ML) candidate at Chandigarh University. It explores the presentation of financial time-series data through interactive visualizations and a responsive dashboard experience.

The project is built around a simple idea: make market information easier to explore without overwhelming the user.

- **GitHub:** [Stfu-diwakar](https://github.com/Stfu-diwakar)
- **LinkedIn:** [Diwakar Jha](https://www.linkedin.com/in/diwakar-jha-064130229/)
- **Portfolio:** [dwkr.lovable.app](https://dwkr.lovable.app/)

## Important note

This application is intended for educational and informational use. Market data is supplied by Yahoo Finance and may be delayed, incomplete or unavailable. This project does not provide investment advice or guarantee real-time exchange quotes. Always verify financial information with an appropriate provider before making decisions.

---

<p align="center">Built with Python by <a href="https://github.com/Stfu-diwakar">DWKR</a>.</p>
