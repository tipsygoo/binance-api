# binance_api

A lightweight Python 3.10+ wrapper for Binance API and WebSocket endpoints, including trading, margin trading, wallet, simple earn, staking, and algorithmic trading support.

## Features

- REST API support for:
  - Spot & margin trading
  - Wallet operations
  - Simple Earn & staking
  - Algo trading endpoints
- WebSocket stream integrations
- Clear structure for extensibility

## Requirements

- Python 3.10+
- `requests`
- `websocket-client`
- `aiohttp` (for async support)

Install dependencies:

```bash
pip install -r requirements.txt
```

# Usage

### Initialize Client
```python
from binance_api.client import BinanceClient

client = BinanceClient(api_key='your_key', api_secret='your_secret')

# Example: Get account info
account = client.wallet.get_account_info()
print(account)
```

### Websocket Streams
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
binance_api/
│
├── client/              # REST endpoint modules
│   ├── trading.py
│   ├── margin.py
│   ├── wallet.py
│   ├── earn.py
│   └── algo.py
│
├── ws/                  # WebSocket handling
│   └── streams.py
│
├── __init__.py
└── ...
```

# License
MIT License

## Next Steps

- `#TODO Remove payload_tail to simplify code.`
- #TODO Continue with all trading enpoints, then staking, simple_earn, convert
- #TODO Complete readme file with more details about the project, usage examples, etc.
- #TODO Unit test, validate one specific error for each class. Not only invalid symbol error.