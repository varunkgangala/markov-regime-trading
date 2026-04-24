# Markov Chain Market Regime Model

## Overview

This project models stock market behavior using a Markov Chain approach. It classifies market states into regimes and predicts the next state based on transition probabilities to generate trading signals.

## Features

* Market regime classification (Bull, Bear, Sideways)
* Transition probability matrix computation
* Next-state prediction using Markov Chains
* Trading signal generation (Buy, Sell, Hold)

## Tech Stack

* Python
* Pandas
* NumPy
* yfinance

## Project Structure

```
markov_quant/
│── data.py
│── markov_model.py
│── strategy.py
│── main.py
```

## Installation

```
pip install pandas numpy yfinance
```

## Usage

```
python main.py
```

## Methodology

* Fetch historical stock data
* Compute daily returns
* Define market states based on return thresholds
* Build transition matrix from observed states
* Predict next market state
* Generate trading signal

## State Definition

* Bull: return > 1%
* Bear: return < -1%
* Sideways: otherwise

## Output

* Current market state
* Predicted next state
* Trading signal

## Use Cases

* Regime-based trading strategies
* Probabilistic modeling of financial markets
* Feature engineering for quantitative models

## Future Improvements

* Extend to Hidden Markov Models
* Incorporate volatility-based states
* Backtest trading strategy performance
* Integrate with real-time data pipeline

## Resume Statement

Developed a Markov Chain-based model to identify market regimes and generate trading signals using transition probabilities.
