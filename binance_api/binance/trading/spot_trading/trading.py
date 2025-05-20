from typing import Optional

from binance_api.binance.auth import Binance
from binance_api.helpers import TimeStampMS


class SpotTrading(Binance):
    """
    A class designed to interact with the Binance API for order data.

    This class offers a variety of methods to interact with the order engine, including creating, canceling,
    and querying orders and order lists. It extends the Binance base class and utilizes class methods to
    perform HTTP GET requests to the Binance API endpoints.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    new_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple
        Create a new order for a given symbol.
    test_new_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, computeCommissionRates: bool = False, **kwargs) -> tuple
        Test new order creation and signature/recvWindow.
    order(cls, symbol: str, orderId: Optional[str] = None, origClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Check an order's status.
    all_orders(cls, symbol: str, orderId: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple
        Retrieve all account orders; active, canceled, or filled.
    open_orders(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve all open orders on a symbol.
    cancel_order(cls, symbol: str, orderId: Optional[str] = None, origClientOrderId: Optional[str] = None, newClientOrderId: Optional[str] = None, cancelRestrictions: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Cancel an active order.
    cancel_all_orders(cls, symbol: str, recvWindow: int = 5000) -> tuple
        Cancels all active orders on a symbol.
    cancel_replace(cls, symbol: str, side: str, orderType: str, cancelReplaceMode: str, quantity: str, price: Optional[str] = None, cancelOrderId: Optional[str] = None, cancelOrigClientOrderId: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple
        Cancels an existing order and places a new order on the same symbol.
    new_order_list_oco(cls, symbol: str, side: str, quantity: str, aboveType: str, belowType: str, abovePrice: Optional[str] = None, belowPrice: Optional[str] = None, aboveTimeInForce: str = 'GTC', belowTimeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple
        Creates an one-cancels-the-other (OCO) pair.
    new_order_list_oto(cls, symbol: str, workingType: str, workingSide: str, workingPrice: str, workingQuantity: str, pendingType: str, pendingSide: str, pendingQuantity: str, workingTimeInForce: str = 'GTC', pendingTimeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple
        Creates an one-trigger-the-other (OTO) pair.
    cancel_order_list(cls, symbol: str, orderListId: Optional[str] = None, listClientOrderId: Optional[str] = None, newClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Cancels an entire order list.
    order_list(cls, orderListId: Optional[str] = None, listClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieves a specific order list based.
    all_order_list(cls, fromId: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple
        Retrieves all order lists.
    open_order_list(cls, recvWindow: int = 5000) -> tuple
        Retrieves all open order lists.
    new_sor_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple
        Places an order using smart order routing (SOR).
    test_new_sor_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, computeCommissionRates: bool = False, **kwargs) -> tuple
        Test new order creation and signature/recvWindow using smart order routing (SOR).
    """
    @classmethod
    def new_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Create a new order for a given symbol.

        This method supports both spot trading and margin trading.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being created.
        side : str
            The side of the order, either 'BUY' or 'SELL'.
        orderType : str
            The type of the order, e.g., 'LIMIT', 'MARKET', 'STOP_LOSS', etc.
        quantity : str
            The quantity of the asset to trade.
        price : str, optional
            The price at which to place the order, by default None.
        timeInForce : str, optional
            The time in force for the order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the order, such as 'icebergQty', 'stopPrice', 'trailingDelta', etc.

        API Notes
        ---------
        Any LIMIT or LIMIT_MAKER type order can be made an iceberg order by sending an icebergQty.
        Any order with an icebergQty MUST have timeInForce set to GTC.
        For STOP_LOSS, STOP_LOSS_LIMIT, TAKE_PROFIT_LIMIT and TAKE_PROFIT orders, trailingDelta can be combined with stopPrice.
        MARKET orders using quoteOrderQty will not break LOT_SIZE filter rules; the order will execute a quantity that will have the notional value as close as possible to quoteOrderQty.
        Trigger order price rules against market price for both MARKET and LIMIT versions:
        - Price above market price: STOP_LOSS BUY, TAKE_PROFIT SELL
        - Price below market price: STOP_LOSS SELL, TAKE_PROFIT BUY

        Additional parameters:
        newClientOrderId: A unique id among open orders. Automatically generated if not sent.
        newOrderRespType: Set the response JSON. ACK, RESULT, or FULL; MARKET and LIMIT order types default to FULL, all other orders default to ACK.
        selfTradePreventionMode: The allowed enums is dependent on what is configured on the symbol.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/order'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&side={side}&type={orderType}'

        if orderType == "MARKET":
            inst.payload = f'{inst.payload}&quantity={quantity}' if not kwargs.get("quoteOrderQty", False) else f'{inst.payload}&quoteOrderQty={kwargs["quoteOrderQty"]}'
        elif orderType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs.get("icebergQty")}'
            inst.payload = inst.payload if not orderType == "LIMIT" else f'{inst.payload}&timeInForce={timeInForce}'
        elif orderType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
        elif orderType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
            inst.payload = f'{inst.payload}&timeInForce={timeInForce}'
        # Optional additional parameters
        inst.payload = inst.payload if not kwargs.get("newClientOrderId", False) else f'{inst.payload}&newClientOrderId={kwargs["newClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyId", False) else f'{inst.payload}&strategyId={kwargs["strategyId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyType", False) else f'{inst.payload}&strategyType={kwargs["strategyType"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def test_new_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, computeCommissionRates: bool = False, **kwargs) -> tuple:
        """
        Test new order creation and signature/recvWindow.

        Creates and validates a new order but does not send it into the matching engine.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being created.
        side : str
            The side of the order, either 'BUY' or 'SELL'.
        orderType : str
            The type of the order, e.g., 'LIMIT', 'MARKET', 'STOP_LOSS', etc.
        quantity : str
            The quantity of the asset to trade.
        price : str, optional
            The price at which to place the order, by default None.
        timeInForce : str, optional
            The time in force for the order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        computeCommissionRates : bool, optional
            Indicates if the commission rates for the order should be computed, by default False.
        **kwargs : dict, optional
            Additional parameters for the order, such as 'icebergQty', 'stopPrice', 'trailingDelta', etc.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/order/test'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&side={side}&type={orderType}'

        if orderType == "MARKET":
            inst.payload = f'{inst.payload}&quantity={quantity}' if not kwargs.get("quoteOrderQty", False) else f'{inst.payload}&quoteOrderQty={kwargs["quoteOrderQty"]}'
        elif orderType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
            inst.payload = inst.payload if not orderType == "LIMIT" else f'{inst.payload}&timeInForce={timeInForce}'
        elif orderType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
        elif orderType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
            inst.payload = f'{inst.payload}&timeInForce={timeInForce}'
        # Optional additional parameters
        inst.payload = inst.payload if not kwargs.get("newClientOrderId", False) else f'{inst.payload}&newClientOrderId={kwargs["newClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyId", False) else f'{inst.payload}&strategyId={kwargs["strategyId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyType", False) else f'{inst.payload}&strategyType={kwargs["strategyType"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&computeCommissionRates={str(computeCommissionRates).lower()}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def order(cls, symbol: str, orderId: Optional[str] = None, origClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Check an order's status.

        Parameters
        ----------
        symbol : str
            The symbol for which the order status is being queried.
        orderId : str, optional
            The ID of the order to query, by default None.
        origClientOrderId : str, optional
            The original client order ID to query, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        Param 'origClientOrderId' or 'orderId' must be sent

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/order'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not orderId else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not (origClientOrderId and not orderId) else f'{inst.payload}&origClientOrderId={origClientOrderId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def all_orders(cls, symbol: str, orderId: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Retrieve all account orders; active, canceled, or filled.

        Parameters
        ----------
        symbol : str
            The symbol for which to fetch orders.
        orderId : int, optional
            The ID of the order to start fetching from, by default None.
        startTime : int, optional
            The start time to fetch orders from, by default None.
        endTime : int, optional
            The end time to fetch orders until, by default None.
        limit : int, optional
            The maximum number of orders to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        If orderId is set, it will get orders >= that orderId. Otherwise most recent orders are returned.
        For some historical orders cummulativeQuoteQty will be < 0, meaning the data is not available at this time.
        If startTime and/or endTime provided, orderId is not required.
        The time between startTime and endTime can't be longer than 24 hours.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/allOrders'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not (orderId and not any([startTime, endTime])) else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not startTime else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not endTime else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def open_orders(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve all open orders on a symbol.

        Be careful when accessing this with no symbol, weight 80.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to fetch open orders, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/openOrders'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}' if not symbol else f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cancel_order(cls, symbol: str, orderId: Optional[str] = None, origClientOrderId: Optional[str] = None, newClientOrderId: Optional[str] = None, cancelRestrictions: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Cancel an active order.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled.
        orderId : str, optional
            The ID of the order to cancel, by default None.
        origClientOrderId : str, optional
            The original client order ID to cancel, by default None.
        newClientOrderId : str, optional
            Used to uniquely identify this cancel, automatically generated by default. By default None.
        cancelRestrictions : str, optional
            Supported values:
            - ONLY_NEW: Cancel will succeed if the order status is NEW.
            - ONLY_PARTIALLY_FILLED: Cancel will succeed if the order status is PARTIALLY_FILLED.
            By default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/order'
        inst.rtype = "DELETE"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not orderId else f'{inst.payload}&orderId={orderId}'
        inst.payload = inst.payload if not (origClientOrderId and not orderId) else f'{inst.payload}&origClientOrderId={origClientOrderId}'
        inst.payload = inst.payload if not newClientOrderId else f'{inst.payload}&newClientOrderId={newClientOrderId}'
        inst.payload = inst.payload if not cancelRestrictions else f'{inst.payload}&cancelRestrictions={cancelRestrictions}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cancel_all_orders(cls, symbol: str, recvWindow: int = 5000) -> tuple:
        """
        Cancels all active orders on a symbol. This includes orders that are part of an order list.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/openOrders'
        inst.rtype = "DELETE"

        inst.payload = f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cancel_replace(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, cancelOrderId: Optional[str] = None, cancelOrigClientOrderId: Optional[str] = None, cancelReplaceMode: str = "STOP_ON_FAILURE", orderRateLimitExceededMode: str = "DO_NOTHING", timeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Cancels an existing order and places a new order on the same symbol.

        Filters and Order Count are evaluated before the processing of the cancellation and order placement occurs.

        A new order that was not attempted (i.e. when newOrderResult: NOT_ATTEMPTED ), will still increase the order count by 1.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        side : str
            The side of the order, either 'BUY' or 'SELL'.
        orderType : str
            The type of the new order, e.g., 'LIMIT', 'MARKET', 'STOP_LOSS', etc.
        quantity : str
            The quantity of the asset to trade.
        price : str, optional
            The price at which to place the new order, by default None.
        cancelOrderId : str, optional
            The ID of the order to cancel, by default None.
        cancelOrigClientOrderId : str, optional
            The original client order ID to cancel, by default None.
        cancelReplaceMode : str, optional
            The mode of cancel and replace operation, by default STOP_ON_FAILURE.
            - STOP_ON_FAILURE: If the cancel request fails, the new order placement will not be attempted.
            - ALLOW_FAILURE: New order placement will be attempted even if cancel request fails.
        orderRateLimitExceededMode:
            Supported values:
            - DO_NOTHING: Will only attempt to cancel the order if account has not exceeded the unfilled order rate limit.
            - CANCEL_ONLY: Will always cancel the order.
            By default DO_NOTHING.
        timeInForce : str, optional
            The time in force for the new order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the new order, such as 'icebergQty', 'stopPrice', 'trailingDelta', etc.

        Additional parameters:
        cancelNewClientOrderId: Used to uniquely identify this cancel. Automatically generated by default.
        newOrderRespType: Set the response JSON. ACK, RESULT, or FULL; MARKET and LIMIT order types default to FULL, all other orders default to ACK.
        selfTradePreventionMode: The allowed enums is dependent on what is configured on the symbol.
        cancelRestrictions: 
            Supported values:
            - ONLY_NEW: Cancel will succeed if the order status is NEW.
            - ONLY_PARTIALLY_FILLED: Cancel will succeed if the order status is PARTIALLY_FILLED.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/order/cancelReplace'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&side={side}&type={orderType}&cancelReplaceMode={cancelReplaceMode}'
        inst.payload = inst.payload if not cancelOrderId else f'{inst.payload}&cancelOrderId={cancelOrderId}'
        inst.payload = inst.payload if not (cancelOrigClientOrderId and not cancelOrderId) else f'{inst.payload}&cancelOrigClientOrderId={cancelOrigClientOrderId}'

        if orderType == "MARKET":
            inst.payload = f'{inst.payload}&quantity={quantity}' if not kwargs.get("quoteOrderQty", False) else f'{inst.payload}&quoteOrderQty={kwargs["quoteOrderQty"]}'
        elif orderType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
            inst.payload = inst.payload if not orderType == "LIMIT" else f'{inst.payload}&timeInForce={timeInForce}'
        elif orderType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
        elif orderType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = f'{inst.payload}&quantity={quantity}'
            inst.payload = inst.payload if not price else f'{inst.payload}&price={price}'
            inst.payload = inst.payload if not kwargs.get("stopPrice", False) else f'{inst.payload}&stopPrice={kwargs["stopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("trailingDelta", False) else f'{inst.payload}&trailingDelta={kwargs["trailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
            inst.payload = f'{inst.payload}&timeInForce={timeInForce}'
        # Optional additional parameters
        inst.payload = inst.payload if not kwargs.get("cancelNewClientOrderId", False) else f'{inst.payload}&cancelNewClientOrderId={kwargs["cancelNewClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyId", False) else f'{inst.payload}&strategyId={kwargs["strategyId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyType", False) else f'{inst.payload}&strategyType={kwargs["strategyType"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'
        inst.payload = inst.payload if not kwargs.get("cancelRestrictions", False) else f'{inst.payload}&cancelRestrictions={kwargs["cancelRestrictions"]}'

        inst.payload = f'{inst.payload}&orderRateLimitExceededMode={orderRateLimitExceededMode}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def new_order_list_oco(cls, symbol: str, side: str, quantity: str, aboveType: str, belowType: str, abovePrice: Optional[str] = None, belowPrice: Optional[str] = None, aboveTimeInForce: str = 'GTC', belowTimeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Creates an one-cancels-the-other (OCO) pair, where activation of one order immediately cancels the other.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        side : str
            The side of the order, either 'BUY' or 'SELL'.
        quantity : str
            The quantity of the asset to trade for the order list.
        aboveType : str
            The type of the order, supported values: STOP_LOSS_LIMIT, STOP_LOSS, LIMIT_MAKER, TAKE_PROFIT, TAKE_PROFIT_LIMIT
        belowType : str
            The type of the order, supported values: STOP_LOSS, STOP_LOSS_LIMIT, TAKE_PROFIT,TAKE_PROFIT_LIMIT
        abovePrice : str, optional
            Can be used if aboveType is STOP_LOSS_LIMIT , LIMIT_MAKER, or TAKE_PROFIT_LIMIT to specify the limit price. By default None.
        belowPrice : str, optional
            Can be used if belowType is STOP_LOSS_LIMIT , LIMIT_MAKER, or TAKE_PROFIT_LIMIT to specify the limit price. By default None.
        aboveTimeInForce : str, optional
            The time in force for the above order, by default 'GTC' (Good Till Cancelled).
        belowTimeInForce : str, optional
            The time in force for the below order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the order, such as 'aboveIcebergQty', 'belowIcebergQty', 'aboveTrailingDelta', 'belowTrailingDelta, etc.

        API Notes
        ---------
        An OCO has 2 orders called the above order and below order.
        One of the orders must be a LIMIT_MAKER/TAKE_PROFIT/TAKE_PROFIT_LIMIT order and the other must be STOP_LOSS or STOP_LOSS_LIMIT order.
        Price restrictions:
            If the OCO is on the SELL side:
                - LIMIT_MAKER/TAKE_PROFIT_LIMIT price > Last Traded Price > STOP_LOSS/STOP_LOSS_LIMIT stopPrice
                - TAKE_PROFIT stopPrice > Last Traded Price > STOP_LOSS/STOP_LOSS_LIMIT stopPrice
            If the OCO is on the BUY side:
                - LIMIT_MAKER/TAKE_PROFIT_LIMIT price < Last Traded Price < stopPrice
                - TAKE_PROFIT stopPrice < Last Traded Price < STOP_LOSS/STOP_LOSS_LIMIT stopPrice
        OCOs add 2 orders to the unfilled order count, EXCHANGE_MAX_ORDERS filter, and the MAX_NUM_ORDERS filter.

        Additional parameters:
        aboveClientOrderId/belowClientOrderId: Arbitrary unique ID. Automatically generated by default.
        newOrderRespType: Set the response JSON. ACK, RESULT, or FULL; MARKET and LIMIT order types default to FULL, all other orders default to ACK.
        selfTradePreventionMode: The allowed enums is dependent on what is configured on the symbol.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/orderList/oco'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&side={side}&quantity={quantity}&aboveType={aboveType}&belowType={belowType}'

        # Above order
        if aboveType == "LIMIT_MAKER":
            inst.payload = inst.payload if not abovePrice else f'{inst.payload}&abovePrice={abovePrice}'
            inst.payload = inst.payload if not kwargs.get("aboveIcebergQty", False) else f'{inst.payload}&aboveIcebergQty={kwargs["aboveIcebergQty"]}'
        elif aboveType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = inst.payload if not kwargs.get("aboveStopPrice", False) else f'{inst.payload}&aboveStopPrice={kwargs["aboveStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("aboveTrailingDelta", False) else f'{inst.payload}&aboveTrailingDelta={kwargs["aboveTrailingDelta"]}'
        elif aboveType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = inst.payload if not abovePrice else f'{inst.payload}&abovePrice={abovePrice}'
            inst.payload = inst.payload if not kwargs.get("aboveStopPrice", False) else f'{inst.payload}&aboveStopPrice={kwargs["aboveStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("aboveTrailingDelta", False) else f'{inst.payload}&aboveTrailingDelta={kwargs["aboveTrailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("aboveIcebergQty", False) else f'{inst.payload}&aboveIcebergQty={kwargs["aboveIcebergQty"]}'
            inst.payload = f'{inst.payload}&aboveTimeInForce={aboveTimeInForce}'
        # Optional additional parameters for above order.
        inst.payload = inst.payload if not kwargs.get("aboveClientOrderId", False) else f'{inst.payload}&aboveClientOrderId={kwargs["aboveClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("aboveStrategyId", False) else f'{inst.payload}&aboveStrategyId={kwargs["aboveStrategyId"]}'
        inst.payload = inst.payload if not kwargs.get("aboveStrategyType", False) else f'{inst.payload}&aboveStrategyType={kwargs["aboveStrategyType"]}'

        # Below order
        if belowType in ["STOP_LOSS", "TAKE_PROFIT"]:
            inst.payload = inst.payload if not kwargs.get("belowStopPrice", False) else f'{inst.payload}&belowStopPrice={kwargs["belowStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("belowTrailingDelta", False) else f'{inst.payload}&belowTrailingDelta={kwargs["belowTrailingDelta"]}'
        elif belowType in ["STOP_LOSS_LIMIT", "TAKE_PROFIT_LIMIT"]:
            inst.payload = inst.payload if not belowPrice else f'{inst.payload}&belowPrice={belowPrice}'
            inst.payload = inst.payload if not kwargs.get("belowStopPrice", False) else f'{inst.payload}&belowStopPrice={kwargs["belowStopPrice"]}'
            inst.payload = inst.payload if not kwargs.get("belowTrailingDelta", False) else f'{inst.payload}&belowTrailingDelta={kwargs["belowTrailingDelta"]}'
            inst.payload = inst.payload if not kwargs.get("belowIcebergQty", False) else f'{inst.payload}&belowIcebergQty={kwargs["belowIcebergQty"]}'
            inst.payload = f'{inst.payload}&belowTimeInForce={belowTimeInForce}'
        # Optional additional parameters for below order.
        inst.payload = inst.payload if not kwargs.get("belowClientOrderId", False) else f'{inst.payload}&belowClientOrderId={kwargs["belowClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("belowStrategyId", False) else f'{inst.payload}&belowStrategyId={kwargs["belowStrategyId"]}'
        inst.payload = inst.payload if not kwargs.get("belowStrategyType", False) else f'{inst.payload}&belowStrategyType={kwargs["belowStrategyType"]}'

        # Optional additional parameters for the list order.
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def new_order_list_oto(cls, symbol: str, workingType: str, workingSide: str, workingPrice: str, workingQuantity: str, pendingType: str, pendingSide: str, pendingQuantity: str, workingTimeInForce: str = 'GTC', pendingTimeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Creates an one-trigger-the-other (OTO) pair, were when the first order is fully filled triggers the second order.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        workingType : str
            The type of the working order, supported values: LIMIT, LIMIT_MAKER
        workingSide : str
            The side of the working order, either 'BUY' or 'SELL'.
        workingPrice : str
            The price at which to place the working order.
        workingQuantity : str
            The quantity of the asset to trade for the working order.
        pendingType : str
            The type of the pending order, e.g., 'LIMIT', 'MARKET', 'STOP_LOSS', etc.
        pendingSide : str
            The side of the pending order, either 'BUY' or 'SELL'.
        pendingQuantity : str
            The quantity of the asset to trade for the pending order.
        workingTimeInForce : str, optional
            The time in force for the working order, by default 'GTC' (Good Till Cancelled).
        pendingTimeInForce : str, optional
            The time in force for the pending order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        The first order is called the working order and must be LIMIT or LIMIT_MAKER. Initially, only the working order goes on the order book.
        The second order is called the pending order. It can be any order type except for MARKET orders using parameter quoteOrderQty.
        The pending order is only placed on the order book when the working order gets fully filled.
        If either the working order or the pending order is cancelled individually, the other order in the order list will also be canceled or expired.

        Additional parameters:
        listClientOrderId/workingClientOrderId/pendingClientOrderId: Arbitrary unique ID. Automatically generated by default.
        newOrderRespType: Set the response JSON. ACK, RESULT, or FULL; MARKET and LIMIT order types default to FULL, all other orders default to ACK.
        selfTradePreventionMode: The allowed enums is dependent on what is configured on the symbol.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/orderList/oto'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&workingType={workingType}&workingSide={workingSide}&workingPrice={workingPrice}&workingQuantity={workingQuantity}&pendingType={pendingType}&pendingSide={pendingSide}&pendingQuantity={pendingQuantity}'

        if workingType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = inst.payload if not kwargs.get("workingIcebergQty", False) else f'{inst.payload}&workingIcebergQty={kwargs["workingIcebergQty"]}'
            inst.payload = inst.payload if not workingType == "LIMIT" else f'{inst.payload}&workingTimeInForce={workingTimeInForce}'
        # Optional additional parameters for working order
        inst.payload = inst.payload if not kwargs.get("workingClientOrderId", False) else f'{inst.payload}&workingClientOrderId={kwargs["workingClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("workingStrategyId", False) else f'{inst.payload}&workingStrategyId={kwargs["workingStrategyId"]}'
        inst.payload = inst.payload if not kwargs.get("workingStrategyType", False) else f'{inst.payload}&workingStrategyType={kwargs["workingStrategyType"]}'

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
        inst.payload = inst.payload if not kwargs.get("pendingStrategyId", False) else f'{inst.payload}&pendingStrategyId={kwargs["pendingStrategyId"]}'
        inst.payload = inst.payload if not kwargs.get("pendingStrategyType", False) else f'{inst.payload}&pendingStrategyType={kwargs["pendingStrategyType"]}'

        # Optional additional parameters for the list order.
        inst.payload = inst.payload if not kwargs.get("listClientOrderId", False) else f'{inst.payload}&listClientOrderId={kwargs["listClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def new_order_list_otoco(cls, symbol: str, workingType: str, workingSide: str, workingPrice: str, workingQuantity: str, pendingSide: str, pendingQuantity: str, pendingAboveType: str, pendingBelowType: str, workingTimeInForce: str = 'GTC', pendingAboveTimeInForce: str = 'GTC', pendingBelowTimeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Creates an OTOCO (One-Triggers-One-Cancels-the-Other), an order list comprised of 3 orders.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        workingType : str
            The type of the working order, supported values: LIMIT, LIMIT_MAKER
        workingSide : str
            The side of the working order, either 'BUY' or 'SELL'.
        workingPrice : str
            The price at which to place the working order.
        workingQuantity : str
            The quantity of the asset to trade for the working order.
        pendingSide : str
            The side of the pending order, either 'BUY' or 'SELL'.
        pendingQuantity : str
            The quantity of the asset to trade for the working order.
        pendingAboveType : str
            The type of the pending abover order, supported values: STOP_LOSS_LIMIT, STOP_LOSS, LIMIT_MAKER, TAKE_PROFIT, TAKE_PROFIT_LIMIT
        pendingBelowType : str
            The type of the pending below order, supported values: STOP_LOSS, STOP_LOSS_LIMIT, TAKE_PROFIT,TAKE_PROFIT_LIMIT
        workingTimeInForce : str, optional
            The time in force for the working order, by default 'GTC' (Good Till Cancelled).
        pendingAboveTimeInForce : str, optional
            The time in force for the pending abover order, by default 'GTC' (Good Till Cancelled).
        pendingBelowTimeInForce : str, optional
            The time in force for the pending below order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        The first order is called the working order and must be LIMIT or LIMIT_MAKER. Initially, only the working order goes on the order book.
        The behavior of the working order is the same as the OTO.
        OTOCO has 2 pending orders (pending above and pending below), forming an OCO pair. The pending orders are only placed on the order book when the working order gets fully filled.
        The rules of the pending above and pending below follow the same rules as the Order list OCO.
        OTOCOs add 3 orders against the unfilled order count, EXCHANGE_MAX_NUM_ORDERS filter, and MAX_NUM_ORDERS filter.

        Additional parameters:
        listClientOrderId/workingClientOrderId/pendingAboveClientOrderId/pendingBelowClientOrderId: Arbitrary unique ID. Automatically generated by default.
        newOrderRespType: Set the response JSON. ACK, RESULT, or FULL; MARKET and LIMIT order types default to FULL, all other orders default to ACK.
        selfTradePreventionMode: The allowed enums is dependent on what is configured on the symbol.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/orderList/otoco'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&workingType={workingType}&workingSide={workingSide}&workingPrice={workingPrice}&workingQuantity={workingQuantity}&pendingSide={pendingSide}&pendingQuantity={pendingQuantity}&pendingAboveType={pendingAboveType}&pendingBelowType={pendingBelowType}'

        if workingType in ["LIMIT", "LIMIT_MAKER"]:
            inst.payload = inst.payload if not kwargs.get("workingIcebergQty", False) else f'{inst.payload}&workingIcebergQty={kwargs["workingIcebergQty"]}'
            inst.payload = inst.payload if not workingType == "LIMIT" else f'{inst.payload}&workingTimeInForce={workingTimeInForce}'
        # Optional additional parameters for working order
        inst.payload = inst.payload if not kwargs.get("workingClientOrderId", False) else f'{inst.payload}&workingClientOrderId={kwargs["workingClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("workingStrategyId", False) else f'{inst.payload}&workingStrategyId={kwargs["workingStrategyId"]}'
        inst.payload = inst.payload if not kwargs.get("workingStrategyType", False) else f'{inst.payload}&workingStrategyType={kwargs["workingStrategyType"]}'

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
        inst.payload = inst.payload if not kwargs.get("pendingAboveStrategyId", False) else f'{inst.payload}&pendingAboveStrategyId={kwargs["pendingAboveStrategyId"]}'
        inst.payload = inst.payload if not kwargs.get("pendingAboveStrategyType", False) else f'{inst.payload}&pendingAboveStrategyType={kwargs["pendingAboveStrategyType"]}'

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
        inst.payload = inst.payload if not kwargs.get("pendingBelowStrategyId", False) else f'{inst.payload}&pendingBelowStrategyId={kwargs["pendingBelowStrategyId"]}'
        inst.payload = inst.payload if not kwargs.get("pendingBelowStrategyType", False) else f'{inst.payload}&pendingBelowStrategyType={kwargs["pendingBelowStrategyType"]}'

        # Optinal additional parameters for the list order
        inst.payload = inst.payload if not kwargs.get("listClientOrderId", False) else f'{inst.payload}&listClientOrderId={kwargs["listClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cancel_order_list(cls, symbol: str, orderListId: Optional[str] = None, listClientOrderId: Optional[str] = None, newClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Cancels an entire order list.

        Canceling an individual order from an order list will cancel the entire order list.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being canceled and replaced.
        orderListId : str, optional
            The ID of the order list to cancel, by default None.
        listClientOrderId : str, optional
            The original client order list ID to cancel, by default None.
        newClientOrderId : str, optional
            Used to uniquely identify this cancel, automatically generated by default. By default None
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/orderList'
        inst.rtype = "DELETE"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not orderListId else f'{inst.payload}&orderListId={orderListId}'
        inst.payload = inst.payload if not (listClientOrderId and not orderListId) else f'{inst.payload}&listClientOrderId={listClientOrderId}'
        inst.payload = inst.payload if not newClientOrderId else f'{inst.payload}&newClientOrderId={newClientOrderId}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def order_list(cls, orderListId: Optional[str] = None, listClientOrderId: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieves a specific order list based on provided optional parameters.

        Parameters
        ----------
        orderListId : str, optional
            The ID of the order list to cancel, by default None.
        listClientOrderId : str, optional
            The original client order list ID to cancel, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/orderList'
        inst.rtype = "GET"

        inst.payload = "" if not orderListId else f'orderListId={orderListId}'
        inst.payload = inst.payload if not (listClientOrderId and not orderListId) else f'listClientOrderId={listClientOrderId}'

        payload_tail = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.payload = payload_tail if not inst.payload else f'{inst.payload}&{payload_tail}'
        inst.signature()

        return inst.submit()

    @classmethod
    def all_order_list(cls, fromId: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 500, recvWindow: int = 5000) -> tuple:
        """
        Retrieves all order lists based on provided optional parameters.

        Parameters
        ----------
        fromId : str, optional
            If supplied, neither startTime or endTime can be provided, by default None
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
        inst.url = f'{inst._base_api}/allOrderList'
        inst.rtype = "GET"

        inst.payload = "" if not fromId else f'fromId={fromId}'
        inst.payload = inst.payload if not (startTime and not fromId) else f'startTime={startTime}'
        inst.payload = inst.payload if not (endTime and not fromId) else f'{inst.payload}{"" if not inst.payload else "&"}endTime={endTime}'

        payload_tail = f'limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.payload = payload_tail if not inst.payload else f'{inst.payload}&{payload_tail}'
        inst.signature()

        return inst.submit()

    @classmethod
    def open_order_list(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieves all open order lists.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/openOrderList'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def new_sor_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Places an order using smart order routing (SOR).

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being created.
        side : str
            The side of the order, either 'BUY' or 'SELL'.
        orderType : str
            The type of the order, accepted values: 'LIMIT' and 'MARKET'.
        quantity : str
            The quantity of the asset to trade.
        price : str, optional
            The price at which to place the order, by default None.
        timeInForce : str, optional
            The time in force for the order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the order, such as 'icebergQty', 'newClientOrderId', etc.

        API Notes
        ---------
        Additional parameters:
        newClientOrderId: A unique id among open orders. Automatically generated if not sent.
        newOrderRespType: Set the response JSON. ACK, RESULT, or FULL; by default FULL.
        selfTradePreventionMode: The allowed enums is dependent on what is configured on the symbol.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/sor/order'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&side={side}&type={orderType}&quantity={quantity}'

        if orderType == "LIMIT":
            inst.payload = f'{inst.payload}&price={price}&timeInForce={timeInForce}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
        # Optional additional parameters
        inst.payload = inst.payload if not kwargs.get("newClientOrderId", False) else f'{inst.payload}&newClientOrderId={kwargs["newClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyId", False) else f'{inst.payload}&strategyId={kwargs["strategyId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyType", False) else f'{inst.payload}&strategyType={kwargs["strategyType"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def test_new_sor_order(cls, symbol: str, side: str, orderType: str, quantity: str, price: Optional[str] = None, timeInForce: str = 'GTC', recvWindow: int = 5000, computeCommissionRates: bool = False, **kwargs) -> tuple:
        """
        Test new order creation and signature/recvWindow using smart order routing (SOR).

        Creates and validates a new order but does not send it into the matching engine.

        Parameters
        ----------
        symbol : str
            The symbol for which the order is being created.
        side : str
            The side of the order, either 'BUY' or 'SELL'.
        orderType : str
            The type of the order, accepted values: 'LIMIT' and 'MARKET'.
        quantity : str
            The quantity of the asset to trade.
        price : str, optional
            The price at which to place the order, by default None.
        timeInForce : str, optional
            The time in force for the order, by default 'GTC' (Good Till Cancelled).
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        computeCommissionRates : bool, optional
            Indicates if the commission rates for the order should be computed, by default False.
        **kwargs : dict, optional
            Additional parameters for the order, such as 'icebergQty', 'newClientOrderId', etc.

        API Notes
        ---------
        Additional parameters:
        newClientOrderId: A unique id among open orders. Automatically generated if not sent.
        newOrderRespType: Set the response JSON. ACK, RESULT, or FULL; by default FULL.
        selfTradePreventionMode: The allowed enums is dependent on what is configured on the symbol.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_api}/sor/order/test'
        inst.rtype = "POST"

        inst.payload = f'symbol={symbol}&side={side}&type={orderType}&quantity={quantity}'

        if orderType == "LIMIT":
            inst.payload = f'{inst.payload}&price={price}&timeInForce={timeInForce}'
            inst.payload = inst.payload if not kwargs.get("icebergQty", False) else f'{inst.payload}&icebergQty={kwargs["icebergQty"]}'
        # Optional additional parameters
        inst.payload = inst.payload if not kwargs.get("newClientOrderId", False) else f'{inst.payload}&newClientOrderId={kwargs["newClientOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyId", False) else f'{inst.payload}&strategyId={kwargs["strategyId"]}'
        inst.payload = inst.payload if not kwargs.get("strategyType", False) else f'{inst.payload}&strategyType={kwargs["strategyType"]}'
        inst.payload = inst.payload if not kwargs.get("newOrderRespType", False) else f'{inst.payload}&newOrderRespType={kwargs["newOrderRespType"]}'
        inst.payload = inst.payload if not kwargs.get("selfTradePreventionMode", False) else f'{inst.payload}&selfTradePreventionMode={kwargs["selfTradePreventionMode"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&computeCommissionRates={str(computeCommissionRates).lower()}&timestamp={TimeStampMS.now()}'
        inst.signature()
        
        return inst.submit()