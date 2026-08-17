import streamlit as st
import plotly.graph_objects as go
import time
from stream import get_order_book
from metrics import compute_metrics

st.set_page_config(page_title="Live Order Book", layout="wide")
st.title("Live Order Book Dashboard")
st.markdown("Real-time order book depth, spread, and order flow imbalance from Binance.")

symbol = st.text_input("Trading Pair", value="BTCUSDT").upper()

placeholder = st.empty()

if "history" not in st.session_state:
    st.session_state.history = []

book = get_order_book(symbol)
m = compute_metrics(book)

st.session_state.history.append({
    "time": time.strftime("%H:%M:%S"),
    "mid_price": m["mid_price"],
    "spread": m["spread"],
    "ofi": m["ofi"],
    "bid_depth": m["bid_depth"],
    "ask_depth": m["ask_depth"]
})
if len(st.session_state.history) > 100:
    st.session_state.history.pop(0)

history = st.session_state.history

with placeholder.container():
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Mid-Price", f"${m['mid_price']:,.2f}")
    col2.metric("Spread", f"${m['spread']:.2f} ({m['spread_bps']:.2f} bps)")
    col3.metric("OFI", f"{m['ofi']:+.3f}", delta="Buyers" if m["ofi"] > 0 else "Sellers")
    col4.metric("Bid/Ask Depth", f"${m['bid_depth']:,.0f} / ${m['ask_depth']:,.0f}")

    st.subheader("Order Book Depth")

    bids = book["bids"]
    asks = book["asks"]

    bid_prices = [b[0] for b in bids]
    bid_volumes = [b[0] * b[1] for b in bids]
    ask_prices = [a[0] for a in asks]
    ask_volumes = [a[0] * a[1] for a in asks]

    fig_depth = go.Figure()

    fig_depth.add_trace(go.Bar(
        x=[-v for v in bid_volumes],
        y=[f"${p:,.0f}" for p in bid_prices],
        orientation="h",
        name="Bids (Buyers)",
        marker_color="#00CC96"
    ))

    fig_depth.add_trace(go.Bar(
        x=ask_volumes,
        y=[f"${p:,.0f}" for p in ask_prices],
        orientation="h",
        name="Asks (Sellers)",
        marker_color="#EF553B"
    ))

    fig_depth.update_layout(
        barmode="relative",
        xaxis_title="Volume ($)",
        yaxis_title="Price Level",
        height=500,
        margin=dict(l=0, r=0, t=30, b=0)
    )

    st.plotly_chart(fig_depth, use_container_width=True)

    if len(history) > 1:
        st.subheader("Order Flow Imbalance Over Time")

        times = [h["time"] for h in history]
        ofis = [h["ofi"] for h in history]
        mids = [h["mid_price"] for h in history]

        fig_ofi = go.Figure()
        fig_ofi.add_trace(go.Scatter(
            x=times, y=ofis,
            mode="lines+markers",
            name="OFI",
            line=dict(color="#636EFA")
        ))
        fig_ofi.add_hline(y=0, line_dash="dash", line_color="gray")
        fig_ofi.update_layout(
            yaxis_title="OFI (-1 to +1)",
            height=300,
            margin=dict(l=0, r=0, t=30, b=0)
        )
        st.plotly_chart(fig_ofi, use_container_width=True)

        st.subheader("Mid-Price Over Time")
        fig_mid = go.Figure()
        fig_mid.add_trace(go.Scatter(
            x=times, y=mids,
            mode="lines+markers",
            name="Mid-Price",
            line=dict(color="#FFA15A")
        ))
        fig_mid.update_layout(
            yaxis_title="Price ($)",
            height=300,
            margin=dict(l=0, r=0, t=30, b=0)
        )
        st.plotly_chart(fig_mid, use_container_width=True)

time.sleep(2)
st.rerun()