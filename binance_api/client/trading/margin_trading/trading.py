from typing import Optional

from binance_api.client.auth import Binance
from binance_api.helpers import TimeStampMS


class MarginTrading(Binance): # TODO test EndPoints 
    """
    A class for handling margin trading operations on the Binance API.

    This class provides various methods to interact with the Binance API for margin trading activities.
    It includes functionalities such as placing new orders, fetching order statuses, canceling orders,
    and retrieving trade histories.

    The class inherits from the Binance base class, which handles authentication and basic API request
    functionalities.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    liquidation_record(isolatedSymbol: str = None, startTime: int = None, endTime: int = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        Fetches the liquidation records for margin trading.
    new_order(symbol: str, side: str, orderType: str, quantity: str, price: str = None, autoRepayAtCancel: bool = True, isIsolated: bool = False, timeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        Places a new order for margin trading.
    order(symbol: str, isIsolated: bool = False, orderId: str = None, origClientOrderId: str = None, recvWindow: int = 5000) -> tuple:
        Fetches the status of a specific order.
    all_orders(symbol: str, isIsolated: bool = False, orderId: str = None, startTime: int = None, endTime: int = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        Fetches all orders for a given symbol.
    open_orders(symbol: str = None, isIsolated: bool = False, recvWindow: int = 5000) -> tuple:
        Fetches all open orders for a given symbol or all symbols.
    cancel_order(symbol: str, isIsolated: bool = False, orderId: str = None, origClientOrderId: str = None, newClientOrderId: str = None, recvWindow: int = 5000) -> tuple:
        Cancels an active order on a symbol.
    cancel_all_orders(symbol: str, isIsolated: bool = False, recvWindow: int = 5000) -> tuple:
        Cancels all active orders on a symbol.
    new_order_list_oco(symbol: str, side: str, quantity: str, price: str, stopPrice: str, stopLimitPrice: str = None, isIsolated: bool = False, autoRepayAtCancel: bool = True, stopLimitTimeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        Places a new OCO (One Cancels the Other) order list.
    new_order_list_oto(symbol: str, workingType: str, workingSide: str, workingPrice: str, workingQuantity: str, pendingType: str, pendingSide: str, pendingQuantity: str, isIsolated: bool = False, autoRepayAtCancel: bool = True, workingTimeInForce: str = "GTC", pendingTimeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        Places a new OTO (One Trigger The Other) order list.
    new_order_list_otoco(symbol: str, workingType: str, workingSide: str, workingPrice: str, workingQuantity: str, pendingSide: str, pendingQuantity: str, pendingAboveType: str, pendingBelowType: str, isIsolated: bool = False, autoRepayAtCancel: bool = True, workingTimeInForce: str = "GTC", pendingAboveTimeInForce: str = "GTC", pendingBelowTimeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        Places a new OTOCO (One Triggers One Cancels the Other) order list.
    cancel_order_list(symbol: str, isIsolated: bool = False, orderListId: str = None, listClientOrderId: str = None, newClientOrderId: str = None, recvWindow: int = 5000) -> tuple:
        Cancels an active order list on a symbol.
    order_list(isIsolated: bool = False, symbol: str = None, orderListId: str = None, listClientOrderId: str = None, recvWindow: int = 5000) -> tuple:
        Fetches the status of a specific order list.
    all_order_list(isIsolated: bool = False, symbol: str = None, fromId: str = None, startTime: int = None, endTime: int = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        Fetches all order lists for a given symbol or all symbols.
    open_order_list(isIsolated: bool = False, symbol: str = None, recvWindow: int = 5000) -> tuple:
        Fetches all open order lists for a given symbol or all symbols.
    rate_limit(isIsolated: bool = False, symbol: str = None, recvWindow: int = 5000) -> tuple:
        Fetches the rate limit status for margin orders.
    trades(symbol: str, isIsolated: bool = False, orderId: str = None, fromId: str = None, startTime: int = None, endTime: int = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        Fetches the trade history for a given symbol.
    manual_liquidation(marginMode: str, symbol: str = None, recvWindow: int = 5000) -> tuple:
        Initiates a manual liquidation process for a margin account.
    """
    @classmethod
    def liquidation_record(cls, isolatedSymbol: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        """
        Fetches the liquidation records for margin trading.

        This method retrieves the liquidation records for margin trading from the Binance API.
        The records can be filtered by isolated symbol, start time, end time, and pagination parameters.

        Parameters
        ----------
        isolatedSymbol : str, optional
            The isolated symbol to filter the liquidation records, by default None.
        startTime : int, optional
            The start time to fetch records from, by default None.
        endTime : int, optional
            The end time to fetch records until, by default None.
        current : int, optional
            The current page number to fetch, by default 1.
        size : int, optional
            The number of records per page. Default is 10; maximum is 100.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/forceLiquidationRec'
        inst.rtype = "GET"

        inst.payload = f'current={current}&size={size}'

        inst.payload = inst.payload if not isolatedSymbol else f'{inst.payload}&isolatedSymbol={isolatedSymbol}'
        inst.payload = inst.payload if not startTime else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not endTime else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def new_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, autoRepayAtCancel: bool = True, isIsolated: bool = False, timeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Places a new order for margin trading.

        This method places a new order for margin trading on the Binance API. The order can be of various types such as
        "LIMIT", "MARKET", "STOP_LOSS", etc. Additional parameters can be specified to customize the order.

        Any order with an icebergQty MUST have timeInForce set to GTC.
        For STOP_LOSS, STOP_LOSS_LIMIT, TAKE_PROFIT_LIMIT and TAKE_PROFIT orders, trailingDelta can be combined with stopPrice.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being created.
        side : str
            The side of the order, either "BUY" or "SELL".
        orderType : str
            The type of the order, e.g., "LIMIT", "MARKET", "STOP_LOSS", etc.
        quantity : str
            The quantity of the asset to trade.
        price : str, optional
            The price at which to place the order, by default None.
        autoRepayAtCancel : bool, optional
            It is suggested to set as “FALSE” to keep liability unrepaid under high frequent new order/cancel order execution, by default True.
        isIsolated : bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        timeInForce : str, optional
            The time in force for the order, by default "GTC" (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters passed to the API (e.g., "icebergQty", "stopPrice", "trailingDelta", "newOrderRespType", "selfTradePreventionMode", "sideEffectType", etc.).

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/order'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&side={side}&type={orderType}'

        if orderType == "MARKET":
            inst.payload = f'{inst.payload}&quantity={quantity}' if not kwargs.get("quoteOrderQty", False) else f'{inst.payload}&quoteOrderQty={kwargs["quoteOrderQty"]}'
        elif orderType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not orderType == "LIMIT" else f'{inst.payload}&timeInForce={timeInForce}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs.get("icebergQty")}&timeInForce={timeInForce}'
        elif orderType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
        elif orderType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = f'{inst.payload}&timeInForce={timeInForce}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
        # Optional additional parameters
        inst.payload = inst.payload if not kwargs.get("newClientOrderId", False) else f'{inst.payload}&newClientOrderId={kwargs["newClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'
        inst.payload = inst.payload if not kwargs.get("sideEffectType", False) else f'{inst.payload}&sideEffectType={kwargs["sideEffectType"]}'

        inst.payload = f'{inst.payload}&autoRepayAtCancel={str(autoRepayAtCancel).lower()}&isIsolated={str(isIsolated).lower()}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def order(cls, symbol: str, isIsolated: bool = False, orderId: Optional[str] = None, origClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Fetches the status of a specific order.

        This method retrieves the status of a specific order from the Binance API.
        Either "orderId" or "origClientOrderId" must be provided to identify the order.

        Parameters
        ----------
        symbol : str
            The symbol for which the order status is being queried.
        isIsolated: bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        orderId : str, optional
            The ID of the order to query, by default None.
        origClientOrderId : str, optional
            The original client order ID to query, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/order'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not orderId else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not (origClientOrderId and not orderId) else f'{inst.payload}&origClientOrderId={origClientOrderId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def all_orders(cls, symbol: str, isIsolated: bool = False, orderId: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Fetches all orders for a given symbol.

        This method retrieves all orders for a specified symbol from the Binance API. The orders can be filtered by
        isolated margin, order ID, start time, end time, and pagination parameters.

        If orderId is set, it will get orders >= that orderId. Otherwise most recent orders are returned.
        For some historical orders "cummulativeQuoteQty" will be < 0, meaning the data is not available at this time.
        The time between startTime and endTime can't be longer than 24 hours.

        Parameters
        ----------
        symbol : str
            The symbol for which to fetch orders.
        isIsolated: bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        orderId : int, optional
            The ID of the order to start fetching from, not required when startTime and/or endTime is provide. By default None.
        startTime : int, optional
            The start time to fetch orders from, by default None.
        endTime : int, optional
            The end time to fetch orders until, by default None.
        limit : int, optional
            The maximum number of orders to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/allOrders'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not orderId else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not (startTime and not orderId) else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not (endTime and not orderId) else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def open_orders(cls, symbol: Optional[str] = None, isIsolated: bool = False, recvWindow: int = 5000) -> tuple:
        """
        Fetches all open orders for a given symbol or all symbols.

        This method retrieves all open orders for a specified symbol or all symbols from the Binance API.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to fetch open orders, by default None.
        isIsolated: bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/openOrders'
        inst.rtype = "GET"

        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&isIsolated={str(isIsolated).lower()}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def cancel_order(cls, symbol: str, isIsolated: bool = False, orderId: Optional[str] = None, origClientOrderId: Optional[str] = None, newClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Cancels an active order on a symbol.

        This method cancels an active order on a specified symbol in the Binance API.
        Either the orderId or the origClientOrderId must be provided to identify the order to cancel.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled.
        isIsolated: bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        orderId : str, optional
            The ID of the order to cancel, by default None.
        origClientOrderId : str, optional
            The original client order ID to cancel, by default None.
        newClientOrderId : str, optional
            Used to uniquely identify this cancel, automatically generated by default. By default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/order'
        inst.rtype = "DELETE"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not orderId else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not (origClientOrderId and not orderId) else f'{inst.payload}&origClientOrderId={origClientOrderId}'
        inst.payload = inst.payload if not newClientOrderId else f'{inst.payload}&newClientOrderId={newClientOrderId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cancel_all_orders(cls, symbol: str, isIsolated: bool = False, recvWindow: int = 5000) -> tuple:
        """
        Cancels all active orders on a symbol.

        This method cancels all active orders on a specified symbol in the Binance API.
        This includes orders that are part of an order list.

        Parameters
        ----------
        symbol : str
            The symbol for which the orders are being canceled.
        isIsolated: bool, optional
            A boolean indicating whether the orders are isolated margin (True) or cross margin (False), by default False.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/openOrders'
        inst.rtype = "DELETE"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def new_order_list_oco(cls, symbol: str, side: str, quantity: str, price: str, stopPrice: str, stopLimitPrice: Optional[str] = None, isIsolated: bool = False, autoRepayAtCancel: bool = True, stopLimitTimeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Places a new OCO (One Cancels the Other) order list.

        This method places a new OCO order list on the Binance API. An OCO order consists of a limit order and a stop-limit order.
        When one of the orders is executed, the other is automatically canceled. This method allows for additional parameters to be
        specified for both the limit and stop-limit orders.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        side : str
            The side of the order, either "BUY" or "SELL".
        quantity : str
            The quantity of the asset to trade for the order list.
        price : str
            The price at which to place the limit order.
        stopPrice : str
            The stop price at which to place the stop-limit order.
        stopLimitPrice : str, optional
            The limit price for the stop-limit order, by default None.
        isIsolated : bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        autoRepayAtCancel: bool, optional
            Only when MARGIN_BUY or AUTO_BORROW_REPAY order takes effect, true means that the debt generated by the order needs to be repaid after the order is cancelled. By default True.
        stopLimitTimeInForce : str, optional
            The time in force for the stop-limit order, by default "GTC" (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters passed to the API (e.g., "limitIcebergQty", "stopIcebergQty", "newOrderRespType", "selfTradePreventionMode", "sideEffectType", etc.).

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/order/oco'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}&side={side}&quantity={quantity}&price={price}&stopPrice={stopPrice}'

        # Limit order
        inst.payload = inst.payload if not kwargs.get("limitIcebergQty", False) else f'{inst.payload}&limitIcebergQty={kwargs["limitIcebergQty"]}'
        inst.payload = inst.payload if not kwargs.get("limitClientOrderId", False) else f'{inst.payload}&limitClientOrderId={kwargs["limitClientOrderId"]}'

        # Stop limit order
        inst.payload = inst.payload if not stopLimitPrice else f'{inst.payload}&stopLimitPrice={stopLimitPrice}'
        inst.payload = inst.payload if not kwargs.get("stopIcebergQty", False) else f'{inst.payload}&stopIcebergQty={kwargs["stopIcebergQty"]}'
        inst.payload = inst.payload if not kwargs.get("stopClientOrderId", False) else f'{inst.payload}&stopClientOrderId={kwargs["stopClientOrderId"]}'
    
        # Optional additional parameters for the list order.
        inst.payload = inst.payload if not kwargs.get("listClientOrderId", False) else f'{inst.payload}&listClientOrderId={kwargs["listClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'
        inst.payload = inst.payload if not kwargs.get("sideEffectType", False) else f'{inst.payload}&sideEffectType={kwargs["sideEffectType"]}'

        inst.payload = f'{inst.payload}&autoRepayAtCancel={str(autoRepayAtCancel).lower()}&stopLimitTimeInForce={stopLimitTimeInForce}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def new_order_list_oto(cls, symbol: str, workingType: str, workingSide: str, workingPrice: str, workingQuantity: str, pendingType: str, pendingSide: str, pendingQuantity: str, isIsolated: bool = False, autoRepayAtCancel: bool = True, workingTimeInForce: str = "GTC", pendingTimeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Places a new OTO (One Trigger The Other) order list.

        This method places a new OTO order list on the Binance API. The first order is called the working order and must be LIMIT or LIMIT_MAKER.
        The second order is called the pending order. It can be any order type except for MARKET orders using parameter quoteOrderQty.
        The pending order is only placed on the order book when the working order gets fully filled.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        workingType : str
            The type of the working order, supported values: "LIMIT", "LIMIT_MAKER"
        workingSide : str
            The side of the working order, either "BUY" or "SELL".
        workingPrice : str
            The price at which to place the working order.
        workingQuantity : str
            The quantity of the asset to trade for the working order.
        pendingType : str
            The type of the pending order, e.g., "LIMIT", "MARKET", "STOP_LOSS", etc.
        pendingSide : str
            The side of the pending order, either "BUY" or "SELL".
        pendingQuantity : str
            The quantity of the asset to trade for the pending order.
        isIsolated : bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        autoRepayAtCancel: bool, optional
            Only when MARGIN_BUY or "AUTO_BORROW_REPAY" order takes effect, true means that the debt generated by the order needs to be repay after the order is cancelled. By default True.
        workingTimeInForce : str, optional
            The time in force for the working order, by default "GTC" (Good Till Cancelled).
        pendingTimeInForce : str, optional
            The time in force for the pending order, by default "GTC" (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters passed to the API (e.g., "workingIcebergQty", "pendingIcebergQty", "newOrderRespType", "selfTradePreventionMode", "sideEffectType", etc.).
        
        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/order/oto'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}&workingType={workingType}&workingSide={workingSide}&workingPrice={workingPrice}&workingQuantity={workingQuantity}&pendingType={pendingType}&pendingSide={pendingSide}&pendingQuantity={pendingQuantity}'

        if workingType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = inst.payload if not kwargs.get("workingIcebergQty", False) else f'{inst.payload}&workingIcebergQty={kwargs["workingIcebergQty"]}'
            inst.payload = inst.payload if not workingType == "LIMIT" else f'{inst.payload}&workingTimeInForce={workingTimeInForce}'
        # Optional additional parameters for working order
        inst.payload = inst.payload if not kwargs.get("workingClientOrderId", False) else f'{inst.payload}&workingClientOrderId={kwargs["workingClientOrderId"]}'

        if pendingType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = inst.payload if not kwargs.get("pendingPrice", False) else f'{inst.payload}&pendingPrice={kwargs["pendingPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingIcebergQty", False) else f'{inst.payload}&pendingIcebergQty={kwargs["pendingIcebergQty"]}'
            inst.payload = inst.payload if not pendingType == "LIMIT" else f'{inst.payload}&pendingTimeInForce={pendingTimeInForce}'
        elif pendingType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = inst.payload if not kwargs.get("pendingStopPrice", False) else f'{inst.payload}&pendingStopPrice={kwargs["pendingStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingTrailingDelta", False) else f'{inst.payload}&pendingTrailingDelta={kwargs["pendingTrailingDelta"]}'
        elif pendingType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = inst.payload if not kwargs.get("pendingPrice", False) else f'{inst.payload}&pendingPrice={kwargs["pendingPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingStopPrice", False) else f'{inst.payload}&pendingStopPrice={kwargs["pendingStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingTrailingDelta", False) else f'{inst.payload}&pendingTrailingDelta={kwargs["pendingTrailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("pendingIcebergQty", False) else f'{inst.payload}&pendingIcebergQty={kwargs["pendingIcebergQty"]}'

            inst.payload = f'{inst.payload}&pendingTimeInForce={pendingTimeInForce}'
        # Optional additional parameters for pending order
        inst.payload = inst.payload if not kwargs.get("pendingClientOrderId", False) else f'{inst.payload}&pendingClientOrderId={kwargs["pendingClientOrderId"]}'

        # Optional additional parameters for the list order.
        inst.payload = inst.payload if not kwargs.get("listClientOrderId", False) else f'{inst.payload}&listClientOrderId={kwargs["listClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'
        inst.payload = inst.payload if not kwargs.get("sideEffectType", False) else f'{inst.payload}&sideEffectType={kwargs["sideEffectType"]}'

        inst.payload = f'{inst.payload}&autoRepayAtCancel={str(autoRepayAtCancel).lower()}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def new_order_list_otoco(cls, symbol: str, workingType: str, workingSide: str, workingPrice: str, workingQuantity: str, pendingSide: str, pendingQuantity: str, pendingAboveType: str, pendingBelowType: str, isIsolated: bool = False, autoRepayAtCancel: bool = True, workingTimeInForce: str = "GTC", pendingAboveTimeInForce: str = "GTC", pendingBelowTimeInForce: str = "GTC", recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Places a new OTOCO (One Triggers One Cancels the Other) order list. An order list comprised of 3 orders.

        This method places a new OTOCO order list on the Binance API. The first order is called the working order and must be LIMIT or LIMIT_MAKER.
        OTOCO has 2 pending orders (pending above and pending below), forming an OCO pair. The pending orders are only placed on the order book when
        the working order gets fully filled.

        The rules of the pending above and pending below follow the same rules as the Order list OCO.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        workingType : str
            The type of the working order, supported values: "LIMIT", "LIMIT_MAKER"
        workingSide : str
            The side of the working order, either "BUY" or "SELL".
        workingPrice : str
            The price at which to place the working order.
        workingQuantity : str
            The quantity of the asset to trade for the working order.
        pendingSide : str
            The side of the pending order, either "BUY" or "SELL".
        pendingQuantity : str
            The quantity of the asset to trade for the working order.
        pendingAboveType : str
            The type of the pending abover order, supported values: "STOP_LOSS_LIMIT", "STOP_LOSS", "LIMIT_MAKER", "TAKE_PROFIT", "TAKE_PROFIT_LIMIT".
        pendingBelowType : str
            The type of the pending below order, supported values: "STOP_LOSS", "STOP_LOSS_LIMIT", "TAKE_PROFIT", "TAKE_PROFIT_LIMIT".
        isIsolated : bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        autoRepayAtCancel: bool, optional
            Only when "MARGIN_BUY" or "AUTO_BORROW_REPAY" order takes effect, true means that the debt generated by the order needs to be repay after the order is cancelled. By default True.
        workingTimeInForce : str, optional
            The time in force for the working order, by default "GTC" (Good Till Cancelled).
        pendingAboveTimeInForce : str, optional
            The time in force for the pending abover order, by default "GTC" (Good Till Cancelled).
        pendingBelowTimeInForce : str, optional
            The time in force for the pending below order, by default "GTC" (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters passed to the API (e.g., "workingIcebergQty", "pendingIcebergQty", "newOrderRespType", "selfTradePreventionMode", "sideEffectType", etc.).

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/order/otoco'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}&workingType={workingType}&workingSide={workingSide}&workingPrice={workingPrice}&workingQuantity={workingQuantity}&pendingSide={pendingSide}&pendingQuantity={pendingQuantity}&pendingAboveType={pendingAboveType}&pendingBelowType={pendingBelowType}'

        if workingType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = inst.payload if not kwargs.get("workingIcebergQty", False) else f'{inst.payload}&workingIcebergQty={kwargs["workingIcebergQty"]}'
            inst.payload = inst.payload if not workingType == "LIMIT" else f'{inst.payload}&workingTimeInForce={workingTimeInForce}'
        # Optional additional parameters for working order
        inst.payload = inst.payload if not kwargs.get("workingClientOrderId", False) else f'{inst.payload}&workingClientOrderId={kwargs["workingClientOrderId"]}'

        # Pending above order
        if pendingAboveType == "LIMIT_MAKER":
            inst.payload = inst.payload if not kwargs.get("pendingAbovePrice", False) else f'{inst.payload}&pendingAbovePrice={kwargs["pendingAbovePrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingAboveIcebergQty", False) else f'{inst.payload}&pendingAboveIcebergQty={kwargs["pendingAboveIcebergQty"]}'
        elif pendingAboveType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = inst.payload if not kwargs.get("pendingAboveStopPrice", False) else f'{inst.payload}&pendingAboveStopPrice={kwargs["pendingAboveStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingAboveTrailingDelta", False) else f'{inst.payload}&pendingAboveTrailingDelta={kwargs["pendingAboveTrailingDelta"]}'
        elif pendingAboveType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = inst.payload if not kwargs.get("pendingAbovePrice", False) else f'{inst.payload}&pendingAbovePrice={kwargs["pendingAbovePrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingAboveStopPrice", False) else f'{inst.payload}&pendingAboveStopPrice={kwargs["pendingAboveStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingAboveTrailingDelta", False) else f'{inst.payload}&pendingAboveTrailingDelta={kwargs["pendingAboveTrailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("pendingAboveIcebergQty", False) else f'{inst.payload}&pendingAboveIcebergQty={kwargs["pendingAboveIcebergQty"]}'

            inst.payload = f'{inst.payload}&pendingAboveTimeInForce={pendingAboveTimeInForce}'
        # Optional additional parameters for pending above order
        inst.payload = inst.payload if not kwargs.get("pendingAboveClientOrderId", False) else f'{inst.payload}&pendingAboveClientOrderId={kwargs["pendingAboveClientOrderId"]}'

        # Pending below order
        if pendingBelowType == "LIMIT_MAKER":
            inst.payload = inst.payload if not kwargs.get("pendingBelowPrice", False) else f'{inst.payload}&pendingBelowPrice={kwargs["pendingBelowPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingBelowIcebergQty", False) else f'{inst.payload}&pendingBelowIcebergQty={kwargs["pendingBelowIcebergQty"]}'
        elif pendingBelowType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = inst.payload if not kwargs.get("pendingBelowStopPrice", False) else f'{inst.payload}&pendingBelowStopPrice={kwargs["pendingBelowStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingBelowTrailingDelta", False) else f'{inst.payload}&pendingBelowTrailingDelta={kwargs["pendingBelowTrailingDelta"]}'
        elif pendingBelowType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = inst.payload if not kwargs.get("pendingBelowPrice", False) else f'{inst.payload}&pendingBelowPrice={kwargs["pendingBelowPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingBelowStopPrice", False) else f'{inst.payload}&pendingBelowStopPrice={kwargs["pendingBelowStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("pendingBelowTrailingDelta", False) else f'{inst.payload}&pendingBelowTrailingDelta={kwargs["pendingBelowTrailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("pendingBelowIcebergQty", False) else f'{inst.payload}&pendingBelowIcebergQty={kwargs["pendingBelowIcebergQty"]}'

            inst.payload = f'{inst.payload}&pendingBelowTimeInForce={pendingBelowTimeInForce}'
        # Optional additional parameters for pending below order
        inst.payload = inst.payload if not kwargs.get("pendingBelowClientOrderId", False) else f'{inst.payload}&pendingBelowClientOrderId={kwargs["pendingBelowClientOrderId"]}'

        # Optinal additional parameters for the list order
        inst.payload = inst.payload if not kwargs.get("listClientOrderId", False) else f'{inst.payload}&listClientOrderId={kwargs["listClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&autoRepayAtCancel={str(autoRepayAtCancel).lower()}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cancel_order_list(cls, symbol: str, isIsolated: bool = False, orderListId: Optional[str] = None, listClientOrderId: Optional[str] = None, newClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Cancels an active order list on a symbol.

        This method cancels an active order list on a specified symbol in the Binance API.
        Either the orderListId or the listClientOrderId must be provided to identify the order list to cancel.

        Parameters
        ----------
        symbol : str
            The symbol for which the order list is being canceled.
        isIsolated : bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        orderListId : str, optional
            The ID of the order list to cancel, by default None.
        listClientOrderId : str, optional
            The original client order list ID to cancel, by default None.
        newClientOrderId : str, optional
            Used to uniquely identify this cancel, automatically generated by default. By default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/orderList'
        inst.rtype = "DELETE"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not orderListId else f'{inst.payload}&orderListId={orderListId}'
        inst.payload = inst.payload if not (listClientOrderId and not orderListId) else f'{inst.payload}&listClientOrderId={listClientOrderId}'
        inst.payload = inst.payload if not newClientOrderId else f'{inst.payload}&newClientOrderId={newClientOrderId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def order_list(cls, isIsolated: bool = False, symbol: Optional[str] = None, orderListId: Optional[str] = None, listClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Fetches the status of a specific order list.

        This method retrieves the status of a specific order list from the Binance API.
        Either "orderListId" or "listClientOrderId" must be provided to identify the order list.

        Parameters
        ----------
        isIsolated: bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        symbol: str, optional
            The symbol for which the order list status is being queried, mandatory for isolated margin, not supported for cross margin.
        orderListId : str, optional
            The ID of the order list to query, by default None.
        listClientOrderId : str, optional
            The original client order list ID to query, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/orderList'
        inst.rtype = "GET"

        inst.payload = f'isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not (isIsolated and symbol) else f'{inst.payload}&symbol={symbol}'
        inst.payload = inst.payload if not orderListId else f'{inst.payload}&orderListId={orderListId}'
        inst.payload = inst.payload if not (listClientOrderId and not orderListId) else f'{inst.payload}&listClientOrderId={listClientOrderId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def all_order_list(cls, isIsolated: bool = False, symbol: Optional[str] = None, fromId: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Fetches all order lists for a given symbol or all symbols.

        This method retrieves all order lists from the Binance API. The order lists can be filtered by
        isolated margin, order ID, start time, end time, and pagination parameters.

        The symbol is mandatory for isolated margin, but not supported for cross margin.

        Parameters
        ----------
        isIsolated: bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        symbol: str, optional
            The symbol for which to fetch order lists, mandatory for isolated margin, not supported for cross margin.
        fromId : str, optional
            The ID of the order list to start fetching from. If supplied, neither startTime nor endTime can be provided, by default None.
        startTime : int, optional
            The start time to fetch order lists from, by default None.
        endTime : int, optional
            The end time to fetch order lists until, by default None.
        limit : int, optional
            The maximum number of order lists to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/allOrderList'
        inst.rtype = "GET"

        inst.payload = f'isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not (isIsolated and symbol) else f'{inst.payload}&symbol={symbol}'
        inst.payload = inst.payload if not fromId else f'{inst.payload}&fromId={fromId}'
        inst.payload = inst.payload if not (startTime and not fromId) else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not (endTime and not fromId) else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def open_order_list(cls, isIsolated: bool = False, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Fetches all open order lists for a given symbol or all symbols.

        This method retrieves all open order lists from the Binance API.
        The orders can be filtered by isolated margin and symbol.

        The symbol is mandatory for isolated margin, but not supported for cross margin.

        Parameters
        ----------
        isIsolated: bool, optional
            A boolean indicating whether the order is isolated margin (True) or cross margin (False), by default False.
        symbol: str, optional
            The symbol for which to fetch open order lists, mandatory for isolated margin, not supported for cross margin.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/openOrderList'
        inst.rtype = "GET"

        inst.payload = f'isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not (isIsolated and symbol) else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def rate_limit(cls, isIsolated: bool = False, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Fetches the rate limit status for margin orders.

        This method retrieves the rate limit status for margin orders from the Binance API.
        The rate limit status can be filtered by isolated margin and symbol.

        Parameters
        ----------
        isIsolated : bool, optional
            A boolean indicating whether the rate limit status is for isolated margin (True) or cross margin (False), by default False.
        symbol : str, optional
            The symbol for which to fetch the rate limit status, mandatory for isolated margin, not supported for cross margin.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/rateLimit/order'
        inst.rtype = "GET"

        inst.payload = f'isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not (isIsolated and symbol) else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def trades(cls, symbol: str, isIsolated: bool = False, orderId: Optional[str] = None, fromId: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Fetches the trade history for a given symbol.

        This method retrieves the trade history for a specified symbol from the Binance API. The trades can be filtered by
        isolated margin, order ID, from ID, start time, end time, and pagination parameters.

        If fromId is set, it will get trades >= that fromId. Otherwise, the trades within the last 24 hours are returned.
        The time between startTime and endTime must be less than 24 hours.

        Parameters
        ----------
        symbol : str
            The symbol for which to fetch trades.
        isIsolated : bool, optional
            A boolean indicating whether the trades are for isolated margin (True) or cross margin (False), by default False.
        orderId : str, optional
            The ID of the order to fetch trades for, by default None.
        fromId : str, optional
            The ID from which to start fetching trades. If supplied, neither startTime nor endTime can be provided, by default None.
        startTime : int, optional
            The start time to fetch trades from, by default None.
        endTime : int, optional
            The end time to fetch trades until, by default None.
        limit : int, optional
            The maximum number of trades to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/myTrades'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}&isIsolated={str(isIsolated).lower()}'

        inst.payload = inst.payload if not orderId else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not (fromId and not orderId) else f'{inst.payload}&fromId={fromId}'
        inst.payload = inst.payload if not (startTime and not (orderId or fromId)) else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not (endTime and not (orderId or fromId)) else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def manual_liquidation(cls, marginMode: str, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Initiates a manual liquidation process for a margin account.

        This method triggers a manual liquidation process for a specified margin account type
        on the Binance API. If the account type is "ISOLATED", the symbol must be provided.

        Parameters
        ----------
        marginMode : str
            The type of the account, either "MARGIN" or "ISOLATED".
        symbol : str, optional
            For "ISOLATED" the symbol must be filled in, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/manual-liquidation'
        inst.rtype = "POST"

        inst.payload = f'type={marginMode}'

        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()