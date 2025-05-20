from typing import Optional

from binance_api.binance.auth import Binance
from binance_api.helpers import TimeStampMS


class MarginMarket(Binance):
    """"""

    @classmethod
    def cross_margin_collateral_ratio(cls) -> tuple:
        """
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/crossMarginCollateralRatio'
        inst.rtype = "GET"

        inst.payload = f'timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def all_cross_margin_pairs(cls, symbol: Optional[str] = None) -> tuple:
        """
        """ 
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/allPairs'
        inst.rtype = "GET"

        inst.payload = f'timestamp={TimeStampMS.now()}' if not symbol else f'symbol={symbol}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()