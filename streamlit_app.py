from datetime import datetime

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import yfinance as yf

st.set_page_config(
    page_title="MarketPulse | Stock Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

dark_mode = st.session_state.dark_mode
bg = "#0b1220" if dark_mode else "#f4f7fb"
panel = "#111c2e" if dark_mode else "#ffffff"
text = "#e8eef8" if dark_mode else "#172338"
muted = "#91a0b7" if dark_mode else "#64748b"
border = "rgba(148,163,184,.16)" if dark_mode else "#e2e8f0"
accent = "#62d6a5"
grid = "rgba(148,163,184,.12)" if dark_mode else "rgba(100,116,139,.14)"

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root {{ color-scheme: {"dark" if dark_mode else "light"}; }}
html, body, [class*="css"] {{ font-family: 'DM Sans', sans-serif; }}
.stApp {{ background: {bg}; color: {text}; }}
[data-testid="stHeader"] {{ background: transparent; }}
[data-testid="stSidebar"] {{ background: {panel}; border-right: 1px solid {border}; }}
.block-container {{ padding-top: 2rem; padding-bottom: 3rem; max-width: 1450px; }}
h1, h2, h3 {{ font-family: 'Manrope', sans-serif; letter-spacing: -.035em; color: {text}; }}
.hero {{ padding: 1.45rem 1.7rem; border: 1px solid {border}; border-radius: 22px;
         background: linear-gradient(120deg, {panel}, {"#172c3c" if dark_mode else "#e8f7f0"}); margin-bottom: 1.4rem; }}
.eyebrow {{ color: {accent}; font-size: .76rem; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; }}
.hero-title {{ font-family: 'Manrope',sans-serif; font-size: clamp(1.8rem,4vw,2.65rem);
               line-height: 1.12; font-weight: 800; margin: .35rem 0 .45rem; color: {text}; }}
.hero-copy {{ color: {muted}; font-size: .98rem; margin: 0; }}
.metric-card {{ background: {panel}; border: 1px solid {border}; border-radius: 17px;
                padding: 1rem 1.1rem; min-height: 112px; }}
.metric-label {{ color: {muted}; font-size: .82rem; font-weight: 600; }}
.metric-value {{ color: {text}; font-family: 'Manrope',sans-serif; font-size: 1.55rem;
                 font-weight: 800; margin-top: .35rem; }}
.section-note {{ color: {muted}; font-size: .88rem; }}
.about-card {{ background: {panel}; border: 1px solid {border}; border-radius: 18px;
               padding: 1.25rem; height: 100%; }}
.pill {{ display:inline-block; padding:.35rem .65rem; margin:.2rem .25rem .2rem 0;
         border:1px solid {border}; border-radius:999px; color:{muted}; font-size:.78rem; }}
a {{ color: {accent} !important; text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
div[data-testid="stMetric"] {{ background:{panel}; border:1px solid {border};
  border-radius:16px; padding:14px 16px; }}
div[data-testid="stMetricLabel"] p {{ color:{muted}; }}
.stTabs [data-baseweb="tab-list"] {{ gap: 8px; }}
.stTabs [data-baseweb="tab"] {{ border-radius:10px; padding:9px 15px; }}
footer {{ visibility:hidden; }}
</style>
""",
    unsafe_allow_html=True,
)


@st.cache_data(ttl=30, show_spinner=False)
def load_stock(symbol: str, period: str, interval: str):
    frame = yf.download(
        symbol,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False,
        threads=False,
    )
    if frame is None or frame.empty:
        return pd.DataFrame()
    if isinstance(frame.columns, pd.MultiIndex):
        frame.columns = frame.columns.get_level_values(0)
    frame = frame.loc[:, ~frame.columns.duplicated()].copy()
    return frame.dropna(subset=["Close"])


def money(value):
    return f"${value:,.2f}"


with st.sidebar:
    st.markdown("## 📈 MarketPulse")
    st.caption("Your market, in focus.")
    st.session_state.dark_mode = st.toggle(
        "Dark appearance", value=st.session_state.dark_mode
    )
    st.markdown("---")
    st.markdown("### Dashboard settings")
    symbol = (
        st.text_input(
            "Stock symbol", value="AAPL", help="Examples: AAPL, MSFT, NVDA, TSLA"
        )
        .strip()
        .upper()
    )
    period = st.selectbox("Time period", ["1d", "5d", "1mo"], index=1)
    interval_options = ["1m", "5m", "15m", "30m", "1h"]
    interval = st.selectbox("Chart interval", interval_options, index=1)
    chart_type = st.radio("Chart style", ["Line", "Candlestick"], horizontal=True)
    compare = st.multiselect(
        "Compare with",
        ["AAPL", "MSFT", "GOOG", "AMZN", "META", "NVDA", "TSLA"],
        default=[],
    )
    refresh = st.button("↻ Refresh market data", use_container_width=True)
    if refresh:
        st.cache_data.clear()
    st.markdown("---")
    st.caption("Data source: Yahoo Finance")
    st.caption("Market data may be delayed and is provided for informational purposes.")

st.markdown(
    """
<div class="hero">
  <div class="eyebrow">MARKET INTELLIGENCE · LIVE TRACKING</div>
  <div class="hero-title">See the market with clarity.</div>
  <p class="hero-copy">Track price action, explore trends and compare stocks in one focused workspace.</p>
</div>
""",
    unsafe_allow_html=True,
)

dashboard_tab, data_tab, about_tab = st.tabs(
    ["📊  Overview", "🧾  Historical data", "ℹ️  About"]
)

with dashboard_tab:
    if not symbol:
        st.info("Enter a stock ticker in the sidebar to get started.")
    else:
        try:
            with st.spinner(f"Loading {symbol} market data..."):
                data = load_stock(symbol, period, interval)
            if data.empty:
                st.warning(
                    "No market data was returned. Check the ticker or choose a different period and interval."
                )
            else:
                latest = float(data["Close"].iloc[-1])
                previous = float(data["Close"].iloc[-2]) if len(data) > 1 else latest
                change = latest - previous
                pct = (change / previous * 100) if previous else 0
                volume = (
                    int(data["Volume"].iloc[-1])
                    if "Volume" in data and pd.notna(data["Volume"].iloc[-1])
                    else 0
                )
                high = float(data["High"].iloc[-1]) if "High" in data else latest
                low = float(data["Low"].iloc[-1]) if "Low" in data else latest

                st.markdown(
                    f"### {symbol} <span class='section-note'>· Latest available session</span>",
                    unsafe_allow_html=True,
                )
                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Latest price", money(latest), f"{pct:+.2f}%")
                m2.metric("Price change", money(change), f"{change:+.2f}")
                m3.metric("Session high", money(high))
                m4.metric("Volume", f"{volume:,}")

                data = data.copy()
                data["MA20"] = data["Close"].rolling(20).mean()
                fig = go.Figure()
                if chart_type == "Candlestick":
                    fig.add_trace(
                        go.Candlestick(
                            x=data.index,
                            open=data["Open"],
                            high=data["High"],
                            low=data["Low"],
                            close=data["Close"],
                            name=symbol,
                            increasing_line_color="#22c58b",
                            decreasing_line_color="#f16b75",
                        )
                    )
                else:
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data["Close"],
                            mode="lines",
                            name=symbol,
                            line=dict(color="#36c995", width=2.6),
                            fill="tozeroy",
                            fillcolor="rgba(54,201,149,.08)",
                        )
                    )
                fig.add_trace(
                    go.Scatter(
                        x=data.index,
                        y=data["MA20"],
                        mode="lines",
                        name="20-period average",
                        line=dict(color="#e7b85c", width=1.7, dash="dot"),
                    )
                )
                for other in compare:
                    if other == symbol:
                        continue
                    try:
                        other_data = load_stock(other, period, interval)
                        if not other_data.empty:
                            fig.add_trace(
                                go.Scatter(
                                    x=other_data.index,
                                    y=other_data["Close"],
                                    mode="lines",
                                    name=other,
                                    line=dict(width=1.8),
                                )
                            )
                    except Exception:
                        continue
                fig.update_layout(
                    template="plotly_dark" if dark_mode else "plotly_white",
                    height=510,
                    margin=dict(l=12, r=12, t=48, b=12),
                    title=dict(
                        text=f"{symbol} · Price movement", x=0.02, font=dict(size=17)
                    ),
                    paper_bgcolor=panel,
                    plot_bgcolor=panel,
                    font=dict(color=text, family="DM Sans"),
                    xaxis=dict(showgrid=False, rangeslider=dict(visible=False)),
                    yaxis=dict(title="Price (USD)", gridcolor=grid, zeroline=False),
                    legend=dict(orientation="h", y=1.08, x=1, xanchor="right"),
                    hovermode="x unified",
                )
                st.plotly_chart(
                    fig, use_container_width=True, config={"displaylogo": False}
                )
                st.caption(
                    f"Showing {len(data):,} observations · Last updated {datetime.now().strftime('%d %b %Y, %H:%M:%S')}"
                )
                st.markdown("#### Quick read")
                q1, q2 = st.columns(2)
                q1.markdown(
                    f"<div class='about-card'><div class='metric-label'>20-period moving average</div><div class='metric-value'>{money(float(data['MA20'].iloc[-1])) if pd.notna(data['MA20'].iloc[-1]) else 'Not enough data'}</div><p class='section-note'>A simple trend reference based on recent closing prices.</p></div>",
                    unsafe_allow_html=True,
                )
                q2.markdown(
                    f"<div class='about-card'><div class='metric-label'>Selected range</div><div class='metric-value'>{period} / {interval}</div><p class='section-note'>Change the period and interval in the sidebar to explore another view.</p></div>",
                    unsafe_allow_html=True,
                )
        except Exception as exc:
            st.error(f"Could not load market data: {exc}")
            st.info(
                "Check your internet connection and ticker symbol, then try refreshing."
            )

with data_tab:
    st.subheader("Historical market data")
    if symbol:
        try:
            table = load_stock(symbol, period, interval)
            if table.empty:
                st.info("No historical data available for this selection.")
            else:
                st.dataframe(
                    table.sort_index(ascending=False),
                    use_container_width=True,
                    height=480,
                )
                csv = table.to_csv().encode("utf-8")
                st.download_button(
                    "⬇ Download CSV",
                    csv,
                    file_name=f"{symbol.lower()}_market_data.csv",
                    mime="text/csv",
                )
        except Exception as exc:
            st.error(f"Unable to load historical data: {exc}")
    else:
        st.info("Enter a stock symbol in the sidebar.")

with about_tab:
    st.markdown("## About MarketPulse")
    st.markdown(
        "A compact stock-market exploration dashboard designed to make market data easier to inspect. It brings together price tracking, interactive charting and quick comparisons in a simple interface."
    )
    left, right = st.columns(2)
    with left:
        st.markdown(
            """
        <div class="about-card">
          <div class="eyebrow">THE PROJECT</div>
          <h3>What it does</h3>
          <p class="section-note">MarketPulse retrieves market history through Yahoo Finance and turns it into interactive visual insights.</p>
          <ul>
            <li>Explore stock prices across multiple time ranges.</li>
            <li>Switch between line and candlestick charts.</li>
            <li>Compare selected tickers on the same chart.</li>
            <li>View and download historical data as CSV.</li>
            <li>Choose a dark or light appearance.</li>
          </ul>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            """
        <div class="about-card">
          <div class="eyebrow">BUILT WITH</div>
          <h3>Technology stack</h3>
          <span class="pill">Python</span><span class="pill">Streamlit</span>
          <span class="pill">Pandas</span><span class="pill">yFinance</span>
          <span class="pill">Plotly</span>
          <p class="section-note">The app uses cached requests to reduce repeated data fetching. Quotes can be delayed, incomplete or unavailable depending on the data provider.</p>
        </div>
        """,
            unsafe_allow_html=True,
        )
    st.markdown("### About the developer")
    st.markdown(
        """
    <div class="about-card">
      <h3>Diwakar Jha</h3>
      <p class="section-note">MCA (AI &amp; ML) Candidate · Chandigarh University</p>
      <p>Interested in building practical applications across Python, AI/ML, data analytics and interactive dashboards. This project explores how financial data can be presented through a clear and accessible interface.</p>
      <p><a href="https://github.com/Stfu-diwakar" target="_blank">GitHub</a> &nbsp;·&nbsp;
      <a href="https://www.linkedin.com/in/diwakar-jha-064130229/" target="_blank">LinkedIn</a> &nbsp;·&nbsp;
      <a href="https://dwkr.lovable.app/" target="_blank">Portfolio</a></p>
    </div>
    """,
        unsafe_allow_html=True,
    )

st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:" + muted + ";font-size:.82rem;'>"
    "Built by <a href='https://github.com/Stfu-diwakar' target='_blank'>DWKR</a>"
    " · Market data powered by Yahoo Finance · For educational purposes only"
    "</div>",
    unsafe_allow_html=True,
)
