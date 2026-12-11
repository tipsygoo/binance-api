**Note:** This project is deprecated and no longer maintained; it is kept here as a portfolio piece.

# binance-api

A lightweight Python 3.10+ wrapper for Binance API and WebSocket endpoints, including trading, margin trading, wallet, simple earn, staking, and algorithmic trading support.

Official Documentation: https://developers.binance.com/docs/binance-spot-api-docs/README

## Features

- REST API support for:
  - Spot & margin trading
  - Wallet operations
  - Simple Earn & staking
  - Algo trading endpoints
- WebSocket stream integrations
- Clear structure for extensibility
- Extensive documentation
- Unit testing included

## Requirements

- Python 3.10+
- `urllib3`
- `websocket-client`
- `certifi`
- `dotenv`

Install dependencies:

```bash
pip install -r requirements.txt
```

# Usage

### Environment Variables

For development purposes, you can set environment variables using a `.env` file or directly on your system. Here's an example of how to do it using a `.env` file:

Create a `.env` file at the root of your project directory (next to this README) and add the following lines:

```plaintext
BINANCE_API_BASE_URL=https://api.binance.com
BINANCE_WSS_ENDPOINT=wss://stream.binance.com:9443
BINANCE_API=api/v3
BINANCE_SAPI=sapi/v1
BINANCE_API_KEY="your-api-key"
BINANCE_SECRET_KEY="your-secret-key"
```

For bash users, you can use the following commands to export these variables directly in your terminal session:

```bash
export BINANCE_API_BASE_URL=https://api.binance.com
export BINANCE_WSS_ENDPOINT=wss://stream.binance.com:9443
export BINANCE_API=api/v3
export BINANCE_SAPI=sapi/v1
export BINANCE_API_KEY="your-api-key"
export BINANCE_SECRET_KEY="your-secret-key"
```

### REST Endpoints
```python
from binance_api.client.exchange import Exchange

# Example: Test connectivity to the Binance API
res = Exchange.ping()
print(res)
```

### Websocket Streams #WIP Websocket Streams are not yet implemented but will be soon!
```python
from binance_api.ws import BinanceWS 

ws = BinanceWS()

def handle_message(msg):
    print(msg)

ws.subscribe_trade('BTCUSDT', handle_message)
```

## Project Structure

The project is organized into several modules:

```bash
.
├── binance_api
│   ├── client                # REST endpoint module
│   │   ├── auth.py
│   │   ├── convert
│   │   ├── dual_investment
│   │   ├── exchange.py
│   │   ├── fiat
│   │   ├── __init__.py
│   │   ├── mining
│   │   ├── simple_earn
│   │   ├── staking
│   │   ├── sub_account
│   │   ├── trading
│   │   │   ├── algo_trading
│   │   │   ├── copy_trading
│   │   │   ├── derivatives_trading
│   │   │   ├── __init__.py
│   │   │   ├── margin_trading
│   │   │   │   ├── account.py
│   │   │   │   ├── exchange.py
│   │   │   │   ├── __init__.py
│   │   │   │   ├── keys.py
│   │   │   │   ├── market.py
│   │   │   │   ├── operations.py
│   │   │   │   └── trading.py
│   │   │   └── spot_trading
│   │   │       ├── account.py
│   │   │       ├── __init__.py
│   │   │       ├── market.py
│   │   │       └── trading.py
│   │   └── wallet
│   │       ├── account.py
│   │       ├── asset.py
│   │       ├── capital.py
│   │       ├── __init__.py
│   ├── errors.py
│   ├── helpers.py
│   ├── __init__.py
├── LICENSE
├── README.md
├── requirements.txt
└── tests
    ├── client
    │   ├── __init__.py
    │   ├── test_auth.py
    │   ├── test_exchange.py
    │   ├── trading
    │   │   ├── __init__.py
    │   │   ├── margin_trading
    │   │   │   ├── __init__.py
    │   │   │   ├── test_account.py
    │   │   │   ├── test_exchange.py
    │   │   │   ├── test_keys.py
    │   │   │   ├── test_market.py
    │   │   │   ├── test_operations.py
    │   │   │   └── test_trading.py
    │   │   └── spot_trading
    │   │       ├── __init__.py
    │   │       ├── test_account.py
    │   │       ├── test_market.py
    │   │       └── test_trading.py
    │   └── wallet
    │       ├── __init__.py
    │       ├── test_account.py
    │       ├── test_asset.py
    │       └── test_capital.py
    ├── __init__.py
    ├── test_errors.py
    └── test_helpers.py
```

# License
MIT License