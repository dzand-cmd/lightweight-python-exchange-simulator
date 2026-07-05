from collections import deque
import bisect
import itertools


class Order:
    def __init__(self, side, price, quantity, order_type="limit"):
        self.id = next(Order.id_counter)
        self.side = side
        self.price = price
        self.quantity = quantity
        self.order_type = order_type

Order.id_counter = itertools.count()


class OrderBook:
    def __init__(self):
        self.bids = {}
        self.asks = {}
        self.bid_prices = [] 
        self.ask_prices = [] 
        self.trades = []

    # -------------------------
    # ORDER ENTRY
    # -------------------------

    def add_order(self, order):
        if order.side == "buy":
            self._match_buy(order)
        else:
            self._match_sell(order)

    # -------------------------
    # BUY SIDE MATCHING
    # -------------------------

    def _match_buy(self, order):
        while order.quantity > 0 and self.ask_prices:
            best_ask = self.ask_prices[0]
            if order.price < best_ask:
                break
            queue = self.asks[best_ask]
            while queue and order.quantity > 0:
                ask_order = queue[0]
                trade_qty = min(order.quantity, ask_order.quantity)
                self.trades.append({
                    "price": best_ask,
                    "quantity": trade_qty
                })
                order.quantity -= trade_qty
                ask_order.quantity -= trade_qty
                if ask_order.quantity == 0:
                    queue.popleft()
            if not queue:
                del self.asks[best_ask]
                self.ask_prices.pop(0)

        if order.quantity > 0:
            self._add_limit(order, self.bids, self.bid_prices, reverse=True)

    # -------------------------
    # SELL SIDE MATCHING
    # -------------------------

    def _match_sell(self, order):
        while order.quantity > 0 and self.bid_prices:
            best_bid = self.bid_prices[0]
            if order.price > best_bid:
                break
            queue = self.bids[best_bid]
            while queue and order.quantity > 0:
                bid_order = queue[0]
                trade_qty = min(order.quantity, bid_order.quantity)
                self.trades.append({
                    "price": best_bid,
                    "quantity": trade_qty
                })
                order.quantity -= trade_qty
                bid_order.quantity -= trade_qty
                if bid_order.quantity == 0:
                    queue.popleft()
            if not queue:
                del self.bids[best_bid]
                self.bid_prices.pop(0)
        if order.quantity > 0:
            self._add_limit(order, self.asks, self.ask_prices, reverse=False)

    # -------------------------
    # ORDER STORAGE
    # -------------------------

    def _add_limit(self, order, book, prices, reverse=False):
        if order.price not in book:
            book[order.price] = deque()
            if reverse:
                bisect.insort_left(prices, -order.price)
            else:
                bisect.insort_left(prices, order.price)

        book[order.price].append(order)

        if reverse:
            prices.sort()
            prices[:] = [-p for p in prices]

    # -------------------------
    # UTILITY
    # -------------------------

    def last_price(self):
        return self.trades[-1]["price"] if self.trades else None

    def mid_price(self):
        if not self.bid_prices or not self.ask_prices:
            return None
        return (self.bid_prices[0] + self.ask_prices[0]) / 2


# -----------------------------
# SIMULATION
# -----------------------------

def run_simulation():
    ob = OrderBook()
    ob.add_order(Order("buy", 100, 10))
    ob.add_order(Order("sell", 102, 5))
    ob.add_order(Order("sell", 99, 8))   
    ob.add_order(Order("buy", 101, 4))

    print("Trades:")
    for t in ob.trades:
        print(t)

    print("\nLast price:", ob.last_price())
    print("Mid price:", ob.mid_price())


if __name__ == "__main__":
    run_simulation()