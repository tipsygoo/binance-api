__doc__ = """
binance_api
===========
A module to cover all the functionalites that are
covered by the Binance API.
"""
from .client.exchange import Exchange

from .client.trading.spot_trading.account import SpotAccount
from .client.trading.spot_trading.market import SpotMarket
from .client.trading.spot_trading.trading import SpotTrading

from .client.trading.margin_trading.account import MarginAccount
from .client.trading.margin_trading.exchange import MarginExchange
from .client.trading.margin_trading.keys import MarginSpecialKey
from .client.trading.margin_trading.market import MarginMarket
from .client.trading.margin_trading.operations import MarginOperations
from .client.trading.margin_trading.trading import MarginTrading

from .client.wallet.account import Account
from .client.wallet.asset import Asset
from .client.wallet.capital import Capital

from .mock_client.trading.spot_trading.mock_trading import MockSpotTrading