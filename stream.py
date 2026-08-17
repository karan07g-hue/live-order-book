import requests

def get_order_book(symbol="BTCUSDT", levels=20):
    """
    Fetch current order book snapshot from Binance.
    Returns dict with 'bids' and 'asks', each a list of [price, quantity] pairs.
    Bids sorted highest first, asks sorted lowest first.
    """

    url = f"https://api.binance.com/api/v3/depth?symbol={symbol}&limit={levels}"
    response = requests.get(url)
    data = response.json()

    # Binance returns strings- convert to floats
    bids = [[float(price), float(qty)] for price, qty in data["bids"]]
    asks = [[float(price), float(qty)] for price, qty in data["asks"]]

    return {
        "bids" : bids,
        "asks" : asks,
        "symbol" : symbol
    }

if __name__ == "__main__":
    book = get_order_book()
    print(f"Symbol:  {book['symbol']}")
    print(f"\nTop 5 Bids (buyers):")
    for price, qty in book["bids"][:5]:
        print(f"  ${price:,.2f}  |  {qty:.4f} BTC")
    print(f"\nTop 5 Asks (sellers):")
    for price, qty in book["asks"][:5]:
        print(f" ${price:,.2f}. | {qty:.4f} BTC")
    print(f"\nBest bid: ${book['bids'][0][0]:,.2f}")
    print(f"Best ask: ${book['asks'][0][0]:,.2f}")
    print(f"Spread:   ${book['asks'][0][0] - book['bids'][0][0]:,.2f}")
