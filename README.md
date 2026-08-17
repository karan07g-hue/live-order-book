# Live Order Book Dashboard

Pulls real-time order book data from Binance, computes microstructure metrics (spread, depth, order flow imbalance), and displays everything in a live-updating Streamlit dashboard that refreshes every 2 seconds.

## What this shows

The order book is two lists: people wanting to buy (bids) and people wanting to sell (asks). The gap between them is the spread. The ratio of volume on each side is order flow imbalance (OFI) — when buyers have more volume sitting in the book, price tends to drift up, and vice versa. This is the core finding from Cont, Kukanov & Stoikov (2014) and it shows up clearly in the dashboard's time series.

Built this because order book microstructure is what market-making firms (Optiver, IMC, SIG) actually look at all day, and I wanted to understand it with real data rather than just reading about it.

## Screenshots

![Dashboard](dashboard.png)

![Time Series](timeseries.png)

## File structure

    .
    ├── stream.py       Fetches order book snapshots from Binance REST API
    ├── metrics.py      Computes mid-price, spread, bid/ask depth, and OFI
    ├── app.py          Streamlit dashboard with depth chart and time series
    └── README.md

## How it works

stream.py hits Binance's public depth endpoint every 2 seconds (no API key needed), pulls the top 20 price levels on each side, and converts everything from strings to floats.

metrics.py takes that snapshot and computes: mid-price (midpoint of best bid and ask), spread (gap between them), dollar depth on each side (price times quantity summed across levels), and OFI which is (bid_depth - ask_depth) / (bid_depth + ask_depth), ranging from -1 (all sellers) to +1 (all buyers).

app.py wires them together in Streamlit with auto-refresh. It stores the last 100 snapshots in session state and plots OFI and mid-price over time so you can watch the correlation live.

## Run it

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

## Limitations

- Uses REST polling every 2 seconds, not a true WebSocket stream. Fine for a dashboard, not for anything latency-sensitive.
- Binance free data only. No equities order book (that requires expensive feeds).
- OFI is computed from resting limit orders only, not from trades hitting the book. A production system would combine both.
- No persistence. Close the tab and the history is gone.

## Reference

Cont, R., Kukanov, A. and Stoikov, S. (2014). The Price Impact of Order Book Events. Journal of Financial Economics, 104(2), 293-320.
