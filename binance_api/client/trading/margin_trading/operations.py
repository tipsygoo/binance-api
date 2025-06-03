from typing import Optional, List

from binance_api.client.auth import Binance
from binance_api.helpers import TimeStampMS

# TODO create margin account to properly test this class
class MarginOperations(Binance):
    """
    Borrow, repay and transfer assets.

    This class provides methods to interact with the Binance API for margin trading operations, including borrowing, repaying, and transferring assets.
    It supports both isolated and cross margin accounts.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    next_hourly_interest_rate(cls, assets: List[str], isIsolated: bool, recvWindow: int = 5000) -> tuple
        Fetch the next hourly interest rate for specified assets.
    interest_history(cls, asset: Optional[str] = None, isolatedSymbol: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000, **kwargs) -> tuple
        Retrieve the interest history for a specified asset.
    borrow_repay(cls, asset: str, amount: str, transactionType: str, isIsolated: bool = False, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Execute a borrow or repay transaction for a specified asset.
    borrow_repay_history(cls, transactionType: str, asset: Optional[str] = None, isolatedSymbol: Optional[str] = None , txId: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple
        Retrieve the borrow and repay history for a specified asset.
    interest_rate_history(cls, asset: str, vipLevel: Optional[int] = None, recvWindow: int = 5000, **kwargs) -> tuple
        Retrieve the interest rate history for a specified asset.
    max_borrowable(cls, asset: str, isolatedSymbol: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve the maximum borrowable amount for a specified asset.
    transfer_history(cls, asset: Optional[str] = None, transferType: Optional[str] = None, isolatedSymbol: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000, **kwargs) -> tuple
        Retrieve the transfer history for a specified asset.
    max_transferable(cls, asset: str, isolatedSymbol: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve the maximum transferable amount for a specified asset.
    """
    @classmethod
    def next_hourly_interest_rate(cls, assets: List[str], isIsolated: bool, recvWindow: int = 5000) -> tuple:
        """
        Fetch the next hourly interest rate for specified assets.

        This method retrieves the next hourly interest rate for a list of assets. The interest rate can be for either isolated or cross margin accounts.

        Parameters
        ----------
        assets : List[str]
            A list of asset symbols for which to fetch the interest rate.
        isIsolated : bool
            A boolean indicating whether the interest rate is for isolated margin (True) or cross margin (False).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/next-hourly-interest-rate'
        inst.rtype = "GET"

        inst.payload = f'assets={",".join([asset.upper() for  asset in assets])}&isIsolated={str(isIsolated).lower()}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def interest_history(cls, asset: Optional[str] = None, isolatedSymbol: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Retrieve the interest history for a specified asset.

        This method fetches the interest history for a given asset. If the `isolatedSymbol` is not provided, the data for cross margin will be returned.

        Parameters
        ----------
        asset : str, optional
            The asset symbol for which to fetch the interest history, by default None.
        isolatedSymbol : str, optional
            The isolated symbol for which to fetch the interest history, by default None.
        current : int, optional
            The current page number for pagination, by default 1.
        size : int, optional
            The number of records per page, by default 10.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the query, such as 'startTime' and 'endTime'.

        API Notes
        ---------
        The max interval between startTime and endTime is 30 days. It is a MUST to ensure data correctness.
        If startTime and endTime are not sent, records of the last 7 days will be returned by default.
        If startTime is sent and endTime is not sent, records of [max(startTime, now-30d), now] will be returned.
        If startTime is not sent and endTime is sent, records of [endTime-7, endTime] will be returned.
        Type in response has 4 enums:
            PERIODIC: Interest charged per hour.
            ON_BORROW: First interest charged on borrow.
            PERIODIC_CONVERTED: Interest charged per hour converted into BNB.
            ON_BORROW_CONVERTED: First interest charged on borrow converted into BNB.
            PORTFOLIO: Interest charged daily on the portfolio margin negative balance.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/interestHistory'
        inst.rtype = "GET"

        inst.payload = f'current={current}&size={size}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'
        inst.payload = inst.payload if not isolatedSymbol else f'{inst.payload}&isolatedSymbol={isolatedSymbol}'

        inst.payload = inst.payload if not kwargs.get("startTime", False) else f'{inst.payload}&startTime={kwargs.get("startTime")}'
        inst.payload = inst.payload if not kwargs.get("endTime", False) else f'{inst.payload}&endTime={kwargs.get("endTime")}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod # FIXME (401) You are not authorized to execute this request.
    def borrow_repay(cls, asset: str, amount: str, transactionType: str, isIsolated: bool = False, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Execute a borrow or repay transaction for a specified asset.

        This method allows you to either borrow or repay a specified amount of an asset. The transaction can be for either isolated or cross margin accounts.

        Parameters
        ----------
        asset : str
            The asset symbol for which to execute the transaction.
        amount : str
            The amount of the asset to borrow or repay.
        transactionType : str
            The type of the transaction, either BORROW or REPAY.
        isIsolated : bool, optional
            A boolean indicating whether the transaction is for isolated margin (True) or cross margin (False). Default is False.
        symbol : str, optional
            The isolated symbol for which to execute the transaction, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/borrow-repay'
        inst.rtype = "POST"

        inst.payload = f'asset={asset}&isIsolated={str(isIsolated).lower()}&amount={amount}&type={transactionType}'
        inst.payload = inst.payload if not (isIsolated and symbol) else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def borrow_repay_history(cls, transactionType: str, asset: Optional[str] = None, isolatedSymbol: Optional[str] = None , txId: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the borrow and repay history for a specified asset.

        This method fetches the history of borrow and repay transactions for a given asset. If the `isolatedSymbol` is not provided, the data for cross margin will be returned.

        Parameters
        ----------
        transactionType : str
            The type of the transaction, either BORROW or REPAY.
        asset : str, optional
            The asset symbol for which to fetch the transaction history, by default None.
        isolatedSymbol : str, optional
            The isolated symbol for which to fetch the transaction history, by default None.
        txId : str, optional
            The transaction ID from the POST /sapi/v1/margin/loan endpoint, by default None.
        current : int, optional
            The current page number for pagination, by default 1.
        size : int, optional
            The number of records per page, by default 10.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        txId or startTime must be sent. txId takes precedence. Response in descending order.
        If an asset is sent, data within 30 days before endTime; If an asset is not sent, data within 7 days before endTime.
        If neither startTime nor endTime is sent, the recent 7-day data will be returned.
        startTime set as endTime - 7 days by default, endTime set as current time by default.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/borrow-repay'
        inst.rtype = "GET"

        inst.payload = f'type={transactionType}&current={current}&size={size}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'
        inst.payload = inst.payload if not isolatedSymbol else f'{inst.payload}&isolatedSymbol={isolatedSymbol}'
        inst.payload = inst.payload if not txId else f'{inst.payload}&txId={txId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod 
    def interest_rate_history(cls, asset: str, vipLevel: Optional[int] = None, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Retrieve the interest rate history for a specified asset.

        This method fetches the historical interest rates for a given asset. If the `vipLevel` is not provided, the data for the default VIP level will be returned.

        Parameters
        ----------
        asset : str
            The asset symbol for which to fetch the interest rate history.
        vipLevel : int, optional
            The VIP level for which to fetch the interest rate history, by default user's vip level.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the query, such as 'startTime' and 'endTime'.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/interestRateHistory'
        inst.rtype = "GET"

        inst.payload = f'asset={asset}'
        inst.payload = inst.payload if not vipLevel else f'{inst.payload}&vipLevel={vipLevel}'

        inst.payload = inst.payload if not kwargs.get("startTime", False) else f'{inst.payload}&startTime={kwargs.get("startTime")}'
        inst.payload = inst.payload if not kwargs.get("endTime", False) else f'{inst.payload}&endTime={kwargs.get("endTime")}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def max_borrowable(cls, asset: str, isolatedSymbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the maximum borrowable amount for a specified asset.

        This method fetches the maximum amount that can be borrowed for a given asset. If the `isolatedSymbol` is not provided, the data for cross margin will be returned.

        Parameters
        ----------
        asset : str
            The asset symbol for which to fetch the maximum borrowable amount.
        isolatedSymbol : str, optional
            The isolated symbol for which to fetch the maximum borrowable amount, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/maxBorrowable'
        inst.rtype = "GET"

        inst.payload = f'asset={asset}'
        inst.payload = inst.payload if not isolatedSymbol else f'{inst.payload}&isolatedSymbol={isolatedSymbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def transfer_history(cls, asset: Optional[str] = None, transferType: Optional[str] = None, isolatedSymbol: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Retrieve the transfer history for a specified asset.

        This method fetches the history of transfer transactions for a given asset. If the `isolatedSymbol` is not provided, the data for cross margin will be returned. The max interval between startTime and endTime is 30 days. Returns data for last 7 days by default.

        Parameters
        ----------
        asset : str, optional
            The asset symbol for which to fetch the transfer history, by default None.
        transferType : str, optional
            The type of the transfer, either ROLL_IN or ROLL_OUT, by default None.
        isolatedSymbol : str, optional
            The isolated symbol for which to fetch the transfer history, by default None.
        current : int, optional
            The current page number for pagination, by default 1.
        size : int, optional
            The number of records per page, by default 10.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the query, such as 'startTime' and 'endTime'.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/transfer'
        inst.rtype = "GET"

        inst.payload = f'current={current}&size={size}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'
        inst.payload = inst.payload if not transferType else f'{inst.payload}&transferType={transferType}'
        inst.payload = inst.payload if not isolatedSymbol else f'{inst.payload}&isolatedSymbol={isolatedSymbol}'

        inst.payload = inst.payload if not kwargs.get("startTime", False) else f'{inst.payload}&startTime={kwargs["startTime"]}'
        inst.payload = inst.payload if not kwargs.get("endTime", False) else f'{inst.payload}&endTime={kwargs["endTime"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def max_transferable(cls, asset: str, isolatedSymbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the maximum transferable amount for a specified asset.

        This method fetches the maximum amount that can be transferred for a given asset. If the `isolatedSymbol` is not provided, the data for cross margin will be returned.

        Parameters
        ----------
        asset : str
            The asset symbol for which to fetch the maximum transferable amount.
        isolatedSymbol : str, optional
            The isolated symbol for which to fetch the maximum transferable amount, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/maxTransferable'
        inst.rtype = "GET"

        inst.payload = f'asset={asset}'
        inst.payload = inst.payload if not isolatedSymbol else f'{inst.payload}&isolatedSymbol={isolatedSymbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()