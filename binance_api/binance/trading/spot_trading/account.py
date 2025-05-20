from typing import Optional

from binance_api.binance.auth import Binance
from binance_api.helpers import TimeStampMS


class SpotAccount(Binance):
    """
    A class to interact with the Binance API for account-related operations.

    This class inherits from the Binance base class and provides methods to retrieve various account-related
    information such as account details, trade history, unfilled order count, prevented matches due to
    Self-Trade Prevention (STP), allocations from Smart Order Routing (SOR), and commission rates for a specific symbol.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    account(omitZeroBalances: bool = True, recvWindow: int = 5000) -> tuple
        Retrieve account information from the Binance API.
    trade_list(symbol: str, orderId: Optional[int] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, fromId: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple
        Retrieve trade information for a specific account and symbol from the Binance API.
    unfilled_order_count(recvWindow: int = 5000) -> tuple
        Retrieve the user's unfilled order count for all intervals from the Binance API.
    prevented_matches(symbol: str, preventedMatchId: Optional[int] = None, orderId: Optional[str] = None, fromPreventedMatchId: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple
        Retrieve the list of orders that were expired due to Self-Trade Prevention (STP).
    allocations(symbol: str, startTime: Optional[int] = None, endTime: Optional[int] = None, fromAllocationId: Optional[int] = None, orderId: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple
        Retrieve allocations resulting from SOR (Smart Order Routing) order placement.
    commision_rates(symbol: str) -> tuple
        Retrieve the current account commission rates for a specific symbol from the Binance API.
    """

    @classmethod
    def account(cls, omitZeroBalances: bool = True, recvWindow: int = 5000) -> tuple:
        """
        Retrieve account information from the Binance API.

        This method constructs a request to the Binance API to fetch account details.
        It allows specifying whether to omit zero balances and a custom receive window.

        Parameters
        ----------
        omitZeroBalances : bool, optional
            If True, zero balances will be omitted from the response. Default is True.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/account'
        inst.rtype = "GET"

        inst.payload = f'omitZeroBalances={str(omitZeroBalances).lower()}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()
        
        return inst.submit()
    
    @classmethod
    def trade_list(cls, symbol: str, orderId: Optional[int] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, fromId: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Retrieve trade information for a specific account and symbol from the Binance API.

        This method constructs a request to the Binance API to fetch trade details for a given symbol.
        It allows specifying various optional parameters such as order ID, start and end times,
        trade ID to fetch from, limit on the number of trades, and a custom receive window.

        Parameters
        ----------
        symbol : str
            The symbol for which to fetch trade information.
        orderId : int, optional
            The order ID to filter trades. This can only be used in combination with the symbol.
        startTime : int, optional
            The start time in milliseconds to filter trades.
        endTime : int, optional
            The end time in milliseconds to filter trades.
        fromId : int, optional
            The trade ID to fetch from. Default gets the most recent trades.
        limit : int, optional
            The maximum number of trades to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/myTrades'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not orderId else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not startTime else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not endTime else f'{inst.payload}&endTime={endTime}'
        inst.payload = inst.payload if not fromId else f'{inst.payload}&fromId={fromId}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def unfilled_order_count(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the user's unfilled order count for all intervals from the Binance API.

        This method constructs a request to the Binance API to fetch the count of unfilled orders.
        It allows specifying a custom receive window.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/rateLimit/order'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def prevented_matches(cls, symbol: str, preventedMatchId: Optional[int] = None, orderId: Optional[str] = None, fromPreventedMatchId: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the list of orders that were expired due to Self-Trade Prevention (STP).

        This method constructs a request to the Binance API to fetch orders that were prevented from matching due to STP.
        It supports various combinations of parameters to filter the results.

        Parameters
        ----------
        symbol : str
            The symbol for which to fetch prevented match information.
        preventedMatchId : int, optional
            The ID of the prevented match. Default is None.
        orderId : str, optional
            The order ID to filter prevented matches. Default is None.
        fromPreventedMatchId : int, optional
            The ID from which to start fetching prevented matches. Default is None.
        limit : int, optional
            The maximum number of prevented matches to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        Param 'preventedMatchId' or 'orderId' most be sent.

        Returns
        -------
        tuple
            A tuple containing the response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/myPreventedMatches'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not (all([symbol, orderId, fromPreventedMatchId]) and not preventedMatchId) else f'{inst.payload}&orderId={orderId}&fromPreventedMatchId={fromPreventedMatchId}&limit={limit}'
        inst.payload = inst.payload if not (all([symbol, orderId]) and not preventedMatchId) else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not all([symbol, preventedMatchId]) else f'{inst.payload}&preventedMatchId={preventedMatchId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def allocations(cls, symbol: str, startTime: Optional[int] = None, endTime: Optional[int] = None, fromAllocationId: Optional[int] = None, orderId: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Retrieve allocations resulting from SOR (Smart Order Routing) order placement.

        This method constructs a request to the Binance API to fetch allocations resulting from SOR order placement.
        It supports various combinations of parameters to filter the results based on symbol, time range, allocation ID, and order ID.

        Parameters
        ----------
        symbol : str
            The symbol for which to fetch allocation information.
        startTime : int, optional
            The start time in milliseconds to filter allocations.
        endTime : int, optional
            The end time in milliseconds to filter allocations.
        fromAllocationId : int, optional
            The allocation ID from which to start fetching allocations.
        orderId : int, optional
            The order ID to filter allocations.
        limit : int, optional
            The maximum number of allocations to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        Supported parameter combinations and their priority when all parameters are sent:
        1. symbol + orderId + fromAllocationId: allocations related to an order by allocation ID
        2. symbol + fromAllocationId: allocations by allocation ID
        3. symbol + orderId: allocations related to an order starting with the oldest
        4. symbol + startTime + endTime: allocations within the time range
        5. symbol + startTime: oldest allocations since startTime
        6. symbol + endTime: newest allocations until endTime
        7. symbol: allocations from oldest to newest

        The time between startTime and endTime can't be longer than 24 hours.

        Returns
        -------
        tuple
            A tuple containing the response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/myAllocations'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not all([orderId, fromAllocationId]) else f'{inst.payload}&orderId={orderId}&fromAllocationId={fromAllocationId}'
        inst.payload = inst.payload if not (fromAllocationId and not orderId) else f'{inst.payload}&fromAllocationId={fromAllocationId}'
        inst.payload = inst.payload if not (orderId and not fromAllocationId) else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not (all([startTime, endTime]) and not any([orderId, fromAllocationId])) else f'{inst.payload}&startTime={startTime}&endTime{endTime}'
        inst.payload = inst.payload if not (startTime and not any([endTime, orderId, fromAllocationId])) else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not (endTime and not any([startTime, orderId, fromAllocationId])) else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def commision_rates(cls, symbol: str) -> tuple:
        """
        Retrieve the current account commission rates for a specific symbol from the Binance API.

        This method constructs a request to the Binance API to fetch the commission rates for the given symbol.

        Parameters
        ----------
        symbol : str
            The symbol for which to fetch commission rates.

        Returns
        -------
        tuple
            A tuple containing the response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/account/commission'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}&timestamp={TimeStampMS.now()}'
        inst.signature()
        
        return inst.submit()