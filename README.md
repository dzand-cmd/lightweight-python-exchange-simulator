# Lightweight Exchange Simulator

**Author:** dzand-cmd  
**Project Type:** Quantitative Research / Algorithmic Trading  
**Language:** Python  
**Status:** Complete  

---

# Lightweight Exchange Simulator

## Overview

This project implements a simplified exchange matching engine in Python that simulates how limit orders interact within an order book. It models the core mechanics of financial exchanges, including bid/ask management and trade execution.

The system supports order insertion, automatic matching, and trade tracking, providing a clean and minimal foundation for understanding market microstructure.

---

## Features

* Limit order book with separate bid and ask sides
* Automatic order matching based on price priority
* Support for partial fills
* Trade execution logging
* Real-time last traded price tracking
* Simple simulation workflow for testing behavior

---

## System Design

The simulator is centered around a single `OrderBook` class:

* **Bids**: Stored as a list of `(price, quantity)` tuples, sorted in descending order (highest price first)
* **Asks**: Stored as a list of `(price, quantity)` tuples, sorted in ascending order (lowest price first)
* **Trades**: Recorded as dictionaries containing execution price and quantity

---

## Matching Logic

Order matching occurs immediately after a new order is added.

* A trade is executed when:
  **highest bid ≥ lowest ask**
* Trade price is determined by the resting order (ask price in this implementation)
* Trade quantity is the minimum of bid and ask quantities
* Partial fills are handled by updating remaining quantities
* Fully filled orders are removed from the book

---

## How to Run
Run the simulation:

   ```bash
   python lightweight_exchange_simulator.py
   ```

---

## Why This Matters

This project demonstrates the fundamental mechanics behind electronic trading systems:

* How liquidity is represented in an order book
* How trades are triggered by price overlap
* How partial executions affect market state

It serves as a foundation for building more advanced systems such as backtesting engines, execution algorithms, and high-frequency trading simulations.

---

## Limitations

* No time-priority within same price level
* Uses simple lists instead of optimized data structures
* No support for market orders or cancellations
* No latency or event-driven modeling

---

## Future Improvements

* Implement price-time priority using queues
* Add market order support
* Introduce order cancellation
* Optimize data structures (e.g., heaps or trees)
* Extend to event-driven architecture
* Add performance benchmarking

---

## Key Takeaway

This project focuses on clarity and correctness of core exchange mechanics rather than complexity, making it a strong starting point for exploring quantitative trading systems and market design.
---
