Lightweight Exchange Simulator

**Author:** Dzandu Selorm(dzand-cmd)  
**Project Type:** Quantitative Research  
**Language:** Python  
**Status:** Complete

---


## Overview

This project implements a lightweight exchange simulator that models a simplified financial exchange matching engine. It simulates order submission, order book updates, and trade execution to replicate core market microstructure dynamics.

The objective is to understand how matching engines work and how orders interact in a limit order book environment under realistic trading conditions.
---

lightweight-exchange-simulator/
│
├── src/
│   ├── exchange_simulator.py   # Core matching engine and order book logic
│
├── README.md                   # Project documentation


## Core Features
- Limit order book implementation
- Order types:
- Market orders
- Limit orders
- Order matching engine (price-time priority)
- Trade execution simulation


## Methodology

The simulator models a simplified exchange:
- Incoming orders are added to the order book
Orders are matched based on:
- Price priority (best price first)
- Time priority (FIFO at same price level)
- Trades are executed when bid/ask conditions are satisfied
- Order book is updated after each execution

Key idea:
- Price formation emerges from the interaction of buy and sell limit orders.

---

## How to Run

git clone https://github.com/dzand-cmd/lightweight-exchange-simulator.git
cd lightweight-exchange-simulator
python src/lightweight_exchange_simulator.py

