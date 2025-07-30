
import random

from time import sleep
from typing import Optional

from binance_api.helpers import TimeStampMS

LATENCY = 0.4  # Emulates the latency of Binance's API call, in seconds.


class MockSpotTrading:
    """Mock class for spot trading API calls."""
    ids = [
        "2z9WkFg1ZFCwoX3U0TUb8g", "2xLPSokIexBELxs5eSQ1Kg", "eXm680UKum7vvzWwUP3cxA",
        "5hAPH94HG2AkxKpv3Yicbw", "fjkxKbZnryrcoEqRKlk5aQ", "i9D8kDSytUt6SN3aLLXspA",
        "kPLYhOzpKABcIDsxOq5qGQ", "s8P02io902mbzveESHFxPg", "rXkXpqPtOHerDnULB6nObA",
        "Fi0Jv5Kz2LmUIKMMGW4YEw", "FXi4GSld7ptuQEax1QFICQ", "bALXqDIC6OIfwZBKD94OZg",
        "HvqH3XK7pvOsiYqPqeK3tA", "vYGrMJhwRPNt3LrYEdtmRQ", "fSkwdNElEbpeLPD2DUTbhA"
    ]

    @staticmethod
    def new_order(symbol: str, side: str, orderType: str, quantity: str, price: str, status="NEW", errorMessage: Optional[str] = None, stopPrice: Optional[str] = None) -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : str
            _description_
        side : str
            _description_
        orderType : str
            _description_
        quantity : str
            _description_
        price : str
            _description_
        status : str, optional
            _description_, by default "NEW".
        errorMessage : str, optional
            _description_, by default None.

        Returns
        -------
        tuple
            A tuple containing the custome mocked response.
        """
        if errorMessage:
            return (400, errorMessage)
        
        executedQty = quantity if status == "FILLED" else "0.00000000"
        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price)) if status == "FILLED" else "0.00000000"

        fills = [{
            "price": price,
            "qty": quantity,
            "commission": "0.0000756",
            "commissionAsset": "BNB",
            "tradeId": 56
        }] if orderType == "MARKET" else []

        sleep(LATENCY)
        return 200, {
            "symbol": symbol,
            "orderId": random.randint(100, 1000),
            "orderListId": -1,
            "clientOrderId": random.choice(MockSpotTrading.ids),
            "transactTime": TimeStampMS.now(),
            "price": "0.00000000" if orderType == "MARKET" else price,
            "origQty": quantity,
            "executedQty": executedQty,
            "cummulativeQuoteQty": cmlQuoteQty,
            "status": status,
            "timeInForce": "GTC",
            "type": orderType,
            "side": side,
            "fills": fills,
            **({"stopPrice": stopPrice} if stopPrice else {})
        }
    
    @staticmethod
    def cancel_order(symbol: str, clientOrderId: str, status: str, orderId: str, side: str, orderType: str, quantity: str, price: str, errorMessage: Optional[str] =None) -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : _type_
            _description_
        clientOrderId : _type_
            _description_
        status : _type_
            _description_
        orderId : _type_
            _description_
        side : _type_
            _description_
        orderType : _type_
            _description_
        quantity : _type_
            _description_
        price : _type_
            _description_
        errorMessage : str, optional
            _description_, by default None.

        Returns
        -------
        tuple
            _description_
        """
        if errorMessage:
            return (400, errorMessage)
        
        sleep(LATENCY)
        return 200, {
            "symbol": symbol,
            "origClientOrderId": clientOrderId,
            "orderId": orderId,
            "orderListId": -1,
            "clientOrderId": random.choice(MockSpotTrading.ids),
            "price": "0.00000000" if orderType == "MARKET" else price,
            "origQty": quantity,
            "executedQty": "0.00000000",
            "cummulativeQuoteQty": "0.00000000",
            "status": status,
            "timeInForce": "GTC",
            "type": orderType,
            "side": side
        }

    @staticmethod
    def order(symbol: str, clientOrderId: str, orderId: str, status: str, side: str, orderType: str, quantity: str, price: str, errorMessage: Optional[str] = None) -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : str
            _description_
        clientOrderId : str
            _description_
        orderId : str
            _description_
        status : str
            _description_
        side : str
            _description_
        orderType : str
            _description_
        quantity : str
            _description_
        price : str
            _description_
        errorMessage : str, optional
            _description_, by default None.

        Returns
        -------
        tuple
            _description_
        """
        if errorMessage:
            return (400, errorMessage)
        
        amount = '{:.8f}'.format(float(quantity) * float(price))

        executedQty = quantity if status == "FILLED" else "0.00000000"
        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price)) if status == "FILLED" else "0.00000000"

        sleep(LATENCY)
        return 200, {
            "symbol": symbol,
            "orderId": orderId,
            "orderListId": -1,
            "clientOrderId": clientOrderId,
            "price": price,
            "origQty": quantity,
            "executedQty": executedQty,
            "cummulativeQuoteQty": cmlQuoteQty,
            "status": status,
            "timeInForce": "GTC",
            "type": orderType,
            "side": side,
            "stopPrice": "0.00000000",
            "icebergQty": "0.00000000",
            "time": TimeStampMS.now(),
            "updateTime": TimeStampMS.now(),
            "isWorking": False if status == "CANCELED" or status == "EXPIRED" else True,
            "origQuoteOrderQty": amount
        }

    @staticmethod
    def new_order_list_oco(symbol: str, side: str, quantity: str, price: str, stopPrice: str, stopLimitPrice: Optional[str] = None, errorMessage: Optional[str] = None, status: str = "NEW", aboveType: str = "STOP_LOSS_LIMIT", belowType: str = "LIMIT_MAKER", timeInForce: str = "GTC") -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : str
            _description_
        side : str
            _description_
        quantity : str
            _description_
        price : str
            _description_
        stopPrice : str
            _description_
        stopLimitPrice : str, optional
            _description_, by default None.
        errorMessage : str, optional
            _description_, by default None.
        status : str, optional
            _description_, by default "NEW".
        aboveType : str, optional
            _description_, by default "STOP_LOSS_LIMIT".
        belowType : str, optional
            _description_, by default "LIMIT_MAKER".
        timeInForce : str, optional
            _description_, by default "GTC".

        Returns
        -------
        tuple
            _description_
        """
        if errorMessage:
            return (400, errorMessage)
        
        orderListId = random.randint(100, 1000) # FIXME change variables names to corresponding above and below orders.
        stopLossOrderId = random.randint(10, 100)
        limitMakerOrderId = random.randint(10, 100)

        stopLossClientId = random.choice(MockSpotTrading.ids)
        limitMakerClientId = random.choice(MockSpotTrading.ids)

        executedQty = "0.00000000" if status == "NEW" else quantity
        cmlQuoteQty = "0.00000000" if status == "NEW" else '{:.8f}'.format(float(executedQty) * float(price))
        transactTime = TimeStampMS.now()

        sleep(LATENCY)
        return 200, {
            "orderListId": orderListId,
            "contingencyType": "OCO",
            "listStatusType": "EXEC_STARTED",
            "listOrderStatus": "EXECUTING",
            "listClientOrderId": random.choice(MockSpotTrading.ids),
            "transactionTime": transactTime,
            "symbol": symbol,
            "orders": [
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "clientOrderId": stopLossClientId
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "clientOrderId": limitMakerClientId
                }
            ],
            "orderReports": [
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": stopLossClientId,
                    "transactTime": transactTime,
                    "price": "0.00000000" if not stopLimitPrice else stopLimitPrice,
                    "origQty": quantity,
                    "executedQty": executedQty,
                    "cummulativeQuoteQty": cmlQuoteQty,
                    "status": status,
                    "timeInForce": timeInForce,
                    "type": aboveType,
                    "side": side,
                    "stopPrice": stopPrice
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": limitMakerClientId,
                    "transactTime": transactTime,
                    "price": price,
                    "origQty": quantity,
                    "executedQty": executedQty,
                    "cummulativeQuoteQty": cmlQuoteQty,
                    "status": status,
                    "timeInForce": timeInForce,
                    "type": belowType,
                    "side": side
                }
            ]
        }

    @staticmethod
    def new_order_list_oto(symbol: str, side: str, quantity: str, price: str, stopPrice: str, stopLimitPrice: Optional[str] = None, errorMessage: Optional[str] = None, status: str = "NEW", aboveType: str = "STOP_LOSS_LIMIT", belowType: str = "LIMIT_MAKER", timeInForce: str = "GTC") -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : str
            _description_
        side : str
            _description_
        quantity : str
            _description_
        price : str
            _description_
        stopPrice : str
            _description_
        stopLimitPrice : str, optional
            _description_, by default None.
        errorMessage : str, optional
            _description_, by default None.
        status : str, optional
            _description_, by default "NEW".
        aboveType : str, optional
            _description_, by default "STOP_LOSS_LIMIT".
        belowType : str, optional
            _description_, by default "LIMIT_MAKER".
        timeInForce : str, optional
            _description_, by default "GTC".

        Returns
        -------
        tuple
            _description_
        """
        if errorMessage:
            return (400, errorMessage)
        
        orderListId = random.randint(100, 1000) # FIXME change variables names to corresponding above and below orders.
        stopLossOrderId = random.randint(10, 100)
        limitMakerOrderId = random.randint(10, 100)

        stopLossClientId = random.choice(MockSpotTrading.ids)
        limitMakerClientId = random.choice(MockSpotTrading.ids)

        executedQty = "0.00000000" if status == "NEW" else quantity
        cmlQuoteQty = "0.00000000" if status == "NEW" else '{:.8f}'.format(float(executedQty) * float(price))
        transactTime = TimeStampMS.now()

        sleep(LATENCY)
        return 200, {
            "orderListId": orderListId,
            "contingencyType": "OTO",
            "listStatusType": "EXEC_STARTED",
            "listOrderStatus": "EXECUTING",
            "listClientOrderId": random.choice(MockSpotTrading.ids),
            "transactionTime": transactTime,
            "symbol": symbol,
            "orders": [
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "clientOrderId": stopLossClientId
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "clientOrderId": limitMakerClientId
                }
            ],
            "orderReports": [
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": stopLossClientId,
                    "transactTime": transactTime,
                    "price": "0.00000000" if not stopLimitPrice else stopLimitPrice,
                    "origQty": quantity,
                    "executedQty": executedQty,
                    "cummulativeQuoteQty": cmlQuoteQty,
                    "status": status,
                    "timeInForce": timeInForce,
                    "type": aboveType,
                    "side": side,
                    "stopPrice": stopPrice
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": limitMakerClientId,
                    "transactTime": transactTime,
                    "price": price,
                    "origQty": quantity,
                    "executedQty": executedQty,
                    "cummulativeQuoteQty": cmlQuoteQty,
                    "status": status,
                    "timeInForce": timeInForce,
                    "type": belowType,
                    "side": side
                }
            ]
        }

    @staticmethod
    def new_order_list_otoco(symbol: str, side: str, quantity: str, price: str, stopPrice: str, stopLimitPrice: Optional[str] = None, errorMessage: Optional[str] = None, status: str = "NEW", aboveType: str = "STOP_LOSS_LIMIT", belowType: str = "LIMIT_MAKER", timeInForce: str = "GTC") -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : str
            _description_
        side : str
            _description_
        quantity : str
            _description_
        price : str
            _description_
        stopPrice : str
            _description_
        stopLimitPrice : str, optional
            _description_, by default None.
        errorMessage : str, optional
            _description_, by default None.
        status : str, optional
            _description_, by default "NEW".
        aboveType : str, optional
            _description_, by default "STOP_LOSS_LIMIT".
        belowType : str, optional
            _description_, by default "LIMIT_MAKER".
        timeInForce : str, optional
            _description_, by default "GTC".

        Returns
        -------
        tuple
            _description_
        """
        if errorMessage:
            return (400, errorMessage)
        
        orderListId = random.randint(100, 1000)
        workingOrderId = random.randint(10, 100)
        stopLossOrderId = random.randint(10, 100)
        limitMakerOrderId = random.randint(10, 100)

        workingOrderClientId = random.choice(MockSpotTrading.ids)
        stopLossClientId = random.choice(MockSpotTrading.ids)
        limitMakerClientId = random.choice(MockSpotTrading.ids)

        executedQty = "0.00000000" if status == "NEW" else quantity
        cmlQuoteQty = "0.00000000" if status == "NEW" else '{:.8f}'.format(float(executedQty) * float(price))
        transactTime = TimeStampMS.now()

        sleep(LATENCY)
        return 200, {
            "orderListId": orderListId,
            "contingencyType": "OTO",
            "listStatusType": "EXEC_STARTED",
            "listOrderStatus": "EXECUTING",
            "listClientOrderId": random.choice(MockSpotTrading.ids),
            "transactionTime": transactTime,
            "symbol": symbol,
            "orders": [
                {
                    "symbol": symbol,
                    "orderId": workingOrderId,
                    "clientOrderId": workingOrderClientId
                },
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "clientOrderId": stopLossClientId
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "clientOrderId": limitMakerClientId
                }
            ],
            "orderReports": [
                {
                    "symbol": symbol, # TODO complete this for OTOCO working order
                    "orderId": workingOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": workingOrderClientId,
                    "transactTime": transactTime,
                    "price": "1.00000000",
                    "origQty": "1.00000000",
                    "executedQty": "0.00000000",
                    "origQuoteOrderQty": "0.000000",
                    "cummulativeQuoteQty": "0.00000000",
                    "status": "NEW",
                    "timeInForce": "GTC",
                    "type": "LIMIT",
                    "side": "SELL",
                },
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": stopLossClientId,
                    "transactTime": transactTime,
                    "price": "0.00000000" if not stopLimitPrice else stopLimitPrice,
                    "origQty": quantity,
                    "executedQty": executedQty,
                    "cummulativeQuoteQty": cmlQuoteQty,
                    "status": status,
                    "timeInForce": timeInForce,
                    "type": aboveType,
                    "side": side,
                    "stopPrice": stopPrice
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": limitMakerClientId,
                    "transactTime": transactTime,
                    "price": price,
                    "origQty": quantity,
                    "executedQty": executedQty,
                    "cummulativeQuoteQty": cmlQuoteQty,
                    "status": status,
                    "timeInForce": timeInForce,
                    "type": belowType,
                    "side": side
                }
            ]
        }

    @staticmethod # FIXME the response should be different for OTOCO orders
    def cancel_order_list(symbol: str, listClientOrderId: str, status: str, orderListId: str, side: str, quantity: str, price: str, stopLimitPrice: str, stopLossOrderId: str, stopLossClientId: str, limitMakerOrderId: str, limitMakerClientId: str, stopPrice: str, contingencyType: str = "OCO", errorMessage: Optional[str] = None) -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : str
            _description_
        listClientOrderId : str
            _description_
        status : str
            _description_
        orderListId : str
            _description_
        side : str
            _description_
        quantity : str
            _description_
        price : str
            _description_
        stopLimitPrice : str
            _description_
        stopLossOrderId : str
            _description_
        stopLossClientId : str
            _description_
        limitMakerOrderId : str
            _description_
        limitMakerClientId : str
            _description_
        stopPrice : str
            _description_
        contingencyType : str, optional
            _description_, by default "OCO".
        errorMessage : str, optional
            _description_, by default None.

        Returns
        -------
        tuple
            _description_
        """
        if errorMessage:
            return (400, errorMessage)
        
        sleep(LATENCY)
        return 200, {
            "orderListId": orderListId,
            "contingencyType": contingencyType,
            "listStatusType": "ALL_DONE",
            "listOrderStatus": "ALL_DONE",
            "listClientOrderId": listClientOrderId,
            "transactionTime": TimeStampMS.now(),
            "symbol": symbol,
            "orders": [
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "clientOrderId": stopLossClientId
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "clientOrderId": limitMakerClientId
                }
            ],
            "orderReports": [
                {
                    "symbol": symbol,
                    "origClientOrderId": stopLossClientId,
                    "orderId": stopLossOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": random.choice(MockSpotTrading.ids),
                    "price": stopLimitPrice,
                    "origQty": quantity,
                    "executedQty": "0.00000000",
                    "cummulativeQuoteQty": "0.00000000",
                    "status": status,
                    "timeInForce": "GTC",
                    "type": "STOP_LOSS_LIMIT",
                    "side": side,
                    "stopPrice": stopPrice
                },
                {
                    "symbol": symbol,
                    "origClientOrderId": limitMakerClientId,
                    "orderId": limitMakerOrderId,
                    "orderListId": orderListId,
                    "clientOrderId": random.choice(MockSpotTrading.ids),
                    "price": price,
                    "origQty": quantity,
                    "executedQty": "0.00000000",
                    "cummulativeQuoteQty": "0.00000000",
                    "status": status,
                    "timeInForce": "GTC",
                    "type": "LIMIT_MAKER",
                    "side": side
                }
            ]
        }

    @staticmethod # FIXME the response should be different for OTOCO orders
    def order_list(symbol: str, status: str, listClientOrderId: str, orderListId: str, stopLossOrderId: str, stopLossClientId: str, limitMakerOrderId: str, limitMakerClientId: str, contingencyType: str = "OCO", errorMessage: Optional[str] = None) -> tuple:
        """
        _summary_

        _description_

        Parameters
        ----------
        symbol : str
            _description_
        status : str
            _description_
        listClientOrderId : str
            _description_
        orderListId : str
            _description_
        stopLossOrderId : str
            _description_
        stopLossClientId : str
            _description_
        limitMakerOrderId : str
            _description_
        limitMakerClientId : str
            _description_
        contingencyType : str, optional
            _description_, by default "OCO".
        errorMessage : str, optional
            _description_, by default None.

        Returns
        -------
        tuple
            _description_
        """
        if errorMessage:
            return (400, errorMessage)

        sleep(LATENCY)
        return 200, {
            "orderListId": orderListId,
            "contingencyType": contingencyType,
            "listStatusType": "EXEC_STARTED" if status != "ALL_DONE" else "ALL_DONE",
            "listOrderStatus": "EXECUTING" if status != "ALL_DONE" else "ALL_DONE",
            "listClientOrderId": listClientOrderId,
            "transactionTime": TimeStampMS.now(),
            "symbol": symbol,
            "orders": [
                {
                    "symbol": symbol,
                    "orderId": stopLossOrderId,
                    "clientOrderId": stopLossClientId
                },
                {
                    "symbol": symbol,
                    "orderId": limitMakerOrderId,
                    "clientOrderId": limitMakerClientId
                }
            ]
        }