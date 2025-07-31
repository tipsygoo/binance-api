from typing import List
from binance_api.client.auth import Binance
from binance_api.helpers import TimeStampMS


class MarginExchange(Binance):
    """
    A class to interact with Binance's margin trading API for small liability conversions.

    This class provides methods to convert small liabilities (less than 10 USDT) to BNB,
    retrieve the list of small liabilities, and fetch the history of such conversions.
    It inherits from the Binance base class, which handles the core API interactions.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    small_liability_convert(assetNames: list, recvWindow: int = 5000) -> tuple
        Convert small liabilities to BNB.
    small_liability(recvWindow: int = 5000) -> tuple
        Retrieve the list of small liabilities.
    small_liability_history(current: int = 1, size: int = 10, recvWindow: int = 5000, **kwargs) -> tuple
        Retrieve the history of small liability conversions.
    """
    @classmethod
    def small_liability_convert(cls, assetNames: List[str], recvWindow: int = 5000) -> tuple:
        """
        Convert small liabilities to BNB.

        This method allows the conversion of small liabilities (less than 10 USDT) to BNB.
        Only one conversion is allowed within a 6-hour period, and a maximum of 10 different
        assets can be converted at a time.

        Parameters
        ----------
        assetNames : list
            The assets list of small liability exchange, Example: assetNames = BTC,ETH.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/exchange-small-liability'
        inst.rtype = "POST"

        assets = assetNames if not assetNames else "["+",".join('"{}"'.format(a.upper()) for a in assetNames)+"]"

        inst.payload = f'assetNames={assets}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def small_liability(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the list of small liabilities.

        This method retrieves the list of small liabilities (less than 10 USDT) that can be converted to BNB.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/exchange-small-liability'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def small_liability_history(cls, current: int = 1, size: int = 10, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Retrieve the history of small liability conversions.

        This method retrieves the history of small liability conversions (less than 10 USDT) to BNB.
        The history can be filtered by pagination parameters and optional start and end times.

        Parameters
        ----------
        current : int, optional
            The current page number. Default is 1.
        size : int, optional
            The number of records per page. Default is 10; maximum is 100.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters passed to the API (e.g., "startTime", "endTime", etc.).

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/exchange-small-liability-history'
        inst.rtype = "GET"

        inst.payload = f'current={current}&size={size}'
        inst.payload = inst.payload if not kwargs.get("startTime", False) else f'{inst.payload}&startTime={kwargs["startTime"]}'
        inst.payload = inst.payload if not kwargs.get("endTime", False) else f'{inst.payload}&endTime={kwargs["endTime"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()