import pandas as pd

class OrderBook:
    def __init__(self):
        self.bids = []  # list of (price, quantity)
        self.asks = []  # list of (price, quantity)
        self.trades = []

    def add_order(self, side, price, quantity):
        if side == 'buy':
            self.bids.append((price, quantity))
            self.bids.sort(key=lambda x: -x[0])  # highest bid first
        elif side == 'sell':
            self.asks.append((price, quantity))
            self.asks.sort(key=lambda x: x[0])  # lowest ask first
        self.match_orders()

    def match_orders(self):
        while self.bids and self.asks and self.bids[0][0] >= self.asks[0][0]:
            bid_price, bid_qty = self.bids[0]
            ask_price, ask_qty = self.asks[0]
            trade_qty = min(bid_qty, ask_qty)
            trade_price = ask_price
            self.trades.append({'price': trade_price, 'quantity': trade_qty})

            # update order quantities
            if bid_qty > trade_qty:
                self.bids[0] = (bid_price, bid_qty - trade_qty)
                self.asks.pop(0)
            elif ask_qty > trade_qty:
                self.asks[0] = (ask_price, ask_qty - trade_qty)
                self.bids.pop(0)
            else:
                self.bids.pop(0)
                self.asks.pop(0)

    def last_price(self):
        if self.trades:
            return self.trades[-1]['price']
        return None

# -----------------------------
# Sample strategy using the exchange
# -----------------------------
def run_simulation():
    ob = OrderBook()
    
    # Add some limit orders
    ob.add_order('buy', 100, 10)
    ob.add_order('sell', 102, 5)
    ob.add_order('sell', 99, 8)  # triggers a trade
    
    # Print trades
    print("Trades executed:")
    for trade in ob.trades:
        print(trade)
    
    print("Last traded price:", ob.last_price())
    print("Remaining bids:", ob.bids)
    print("Remaining asks:", ob.asks)

if __name__ == "__main__":
    run_simulation()