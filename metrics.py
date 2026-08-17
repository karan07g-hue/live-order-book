def compute_metrics(order_book):
    """
    Compute microstructure metrics from an order book snapshot.
    Returns dict with mid_price, spread, bid_depth, ask_depth, ofi.
    """
    bids = order_book["bids"]
    asks = order_book["asks"]

    best_bid = bids[0][0]
    best_ask = asks[0][0]

    mid_price = (best_bid + best_ask) / 2
    spread = best_ask - best_bid

    bid_depth = sum(price * qty for price, qty in bids)
    ask_depth = sum(price * qty for price, qty in asks)

    ofi = (bid_depth - ask_depth) / (bid_depth + ask_depth)

    return {
        "mid_price": mid_price,
        "spread": spread,
        "spread_bps": (spread / mid_price) * 10000,
        "best_bid": best_bid,
        "best_ask": best_ask,
        "bid_depth": bid_depth,
        "ask_depth": ask_depth,
        "ofi": ofi
    }

if __name__ == "__main__":
    from stream import get_order_book

    book = get_order_book()
    m = compute_metrics(book)

    print(f"Mid-price:    ${m['mid_price']:,.2f}")
    print(f"Spread:       ${m['spread']:.2f} ({m['spread_bps']:.2f} bps)")
    print(f"Best bid:     ${m['best_bid']:,.2f}")
    print(f"Best ask:     ${m['best_ask']:,.2f}")
    print(f"Bid depth:    ${m['bid_depth']:,.0f}")
    print(f"Ask depth:    ${m['ask_depth']:,.0f}")
    print(f"OFI:          {m['ofi']:+.4f}")
    print(f"Interpretation: {'Buyers dominating' if m['ofi'] > 0 else 'Sellers dominating'}")
