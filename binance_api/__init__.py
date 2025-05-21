__doc__ = """
binance_api
===========
A module to cover all the functionalites that
are covered by the Binance API.
"""
from .binance.exchange import Exchange

from .binance.trading.spot_trading.account import SpotAccount
from .binance.trading.spot_trading.market import SpotMarket
from .binance.trading.spot_trading.trading import SpotTrading

from .binance.trading.margin_trading.market import MarginMarket

from .binance.wallet.account import Account
from .binance.wallet.asset import Asset
from .binance.wallet.capital import Capital