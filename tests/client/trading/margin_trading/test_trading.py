import os
import json
from unittest.mock import patch, MagicMock

from binance_api.client.trading.margin_trading.trading import MarginTrading


class TestMarginTrading:
    """Test suite for the MarginTrading class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Mock environment variables
        self.mock_env = {
            "BINANCE_API": "api/v3",
            "BINANCE_SAPI": "sapi/v1",
            "BINANCE_API_BASE_URL": "https://api.binance.com",
            "BINANCE_PUBLIC_KEY": "test_public_key",
            "BINANCE_SECRET_KEY": "test_secret_key",
            "URL_CONNECT_TIMEOUT": "1",
            "URL_READ_TIMEOUT": "4"
        }
        
        # Apply environment variable patches
        for key, value in self.mock_env.items():
            os.environ[key] = value

    def teardown_method(self):
        """Clean up after each test method."""
        # Remove test environment variables
        for key in self.mock_env.keys():
            if key in os.environ:
                del os.environ[key]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_liquidation_record_successful_fetch(self, mock_timeout, mock_pool_manager):
        """Test the liquidation_record method successfully fetches liquidation records."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_liquidation_record = {
            "rows": [
                {
                    "avgPrice": "0.00388359",
                    "executedQty": "31.39000000",
                    "orderId": 180015097,
                    "price": "0.00388110",
                    "qty": "31.39000000",
                    "side": "SELL",
                    "symbol": "BNBBTC",
                    "timeInForce": "GTC",
                    "isIsolated": True,
                    "updatedTime": 1558941374745
                }
            ],
            "total": 1
        }
        mock_response.data.decode.return_value = json.dumps(sample_liquidation_record)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the liquidation_record method
        status, data = MarginTrading.liquidation_record(
            isolatedSymbol="BNBBTC",
            startTime=1558941374745,
            endTime=1558941374746,
            current=1,
            size=10
        )

        # Verify the results
        assert status == 200
        assert data == sample_liquidation_record
        assert data["total"] == 1
        assert len(data["rows"]) == 1
        assert data["rows"][0]["symbol"] == "BNBBTC"
        assert data["rows"][0]["side"] == "SELL"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "margin/forceLiquidationRec" in args[1]
        assert "current=1" in args[1]
        assert "size=10" in args[1]
        assert "isolatedSymbol=BNBBTC" in args[1]
        assert "startTime=1558941374745" in args[1]
        assert "endTime=1558941374746" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_new_order_limit_order_placement(self, mock_timeout, mock_pool_manager):
        """Test the new_order method successfully places a LIMIT order."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_new_order = {
            "symbol": "BTCUSDT",
            "orderId": 28,
            "orderListId": -1,
            "clientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
            "transactTime": 1507725176595,
            "price": "20000.00000000",
            "origQty": "5.00000000",
            "executedQty": "5.00000000",
            "cummulativeQuoteQty": "100000.00000000",
            "status": "FILLED",
            "timeInForce": "GTC",
            "type": "LIMIT",
            "side": "BUY",
            "marginBuyBorrowAmount": "5.00000000",
            "marginBuyBorrowAsset": "BTC",
            "isIsolated": False,
            "fills": [
                {
                    "price": "20000.00000000",
                    "qty": "5.00000000",
                    "commission": "0.00000000",
                    "commissionAsset": "BTC",
                    "tradeId": 1
                }
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_new_order)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_order method
        status, data = MarginTrading.new_order(
            symbol="BTCUSDT",
            side="BUY",
            orderType="LIMIT",
            quantity="5.00000000",
            price="20000.00000000",
            timeInForce="GTC",
            isIsolated=False
        )

        # Verify the results
        assert status == 200
        assert data == sample_new_order
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 28
        assert data["type"] == "LIMIT"
        assert data["side"] == "BUY"
        assert data["price"] == "20000.00000000"
        assert data["origQty"] == "5.00000000"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "margin/order" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "side=BUY" in args[1]
        assert "type=LIMIT" in args[1]
        assert "quantity=5.00000000" in args[1]
        assert "price=20000.00000000" in args[1]
        assert "timeInForce=GTC" in args[1]
        assert "isIsolated=false" in args[1]
        assert "autoRepayAtCancel=true" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_new_order_market_order_placement(self, mock_timeout, mock_pool_manager):
        """Test the new_order method successfully places a MARKET order."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_market_order = {
            "symbol": "BTCUSDT",
            "orderId": 29,
            "orderListId": -1,
            "clientOrderId": "marketOrder123",
            "transactTime": 1507725176595,
            "price": "0.00000000",
            "origQty": "0.50000000",
            "executedQty": "0.50000000",
            "cummulativeQuoteQty": "10000.00000000",
            "status": "FILLED",
            "timeInForce": "IOC",
            "type": "MARKET",
            "side": "SELL",
            "marginBuyBorrowAmount": "0.00000000",
            "marginBuyBorrowAsset": "",
            "isIsolated": True,
            "fills": [
                {
                    "price": "20000.00000000",
                    "qty": "0.50000000",
                    "commission": "0.00000000",
                    "commissionAsset": "USDT",
                    "tradeId": 2
                }
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_market_order)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_order method with MARKET type
        status, data = MarginTrading.new_order(
            symbol="BTCUSDT",
            side="SELL",
            orderType="MARKET",
            quantity="0.50000000",
            isIsolated=True
        )

        # Verify the results
        assert status == 200
        assert data == sample_market_order
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 29
        assert data["type"] == "MARKET"
        assert data["side"] == "SELL"
        assert data["status"] == "FILLED"
        assert data["isIsolated"] == True

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "margin/order" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "side=SELL" in args[1]
        assert "type=MARKET" in args[1]
        assert "quantity=0.50000000" in args[1]
        assert "isIsolated=true" in args[1]
        assert "autoRepayAtCancel=true" in args[1]
        # For MARKET orders, price should not be in the payload
        assert "price=" not in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_order_status_query_by_order_id(self, mock_timeout, mock_pool_manager):
        """Test the order method successfully retrieves order status by orderId."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_order = {
            "symbol": "BTCUSDT",
            "orderId": 28,
            "orderListId": -1,
            "clientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
            "price": "20000.00000000",
            "origQty": "5.00000000",
            "executedQty": "5.00000000",
            "cummulativeQuoteQty": "100000.00000000",
            "status": "FILLED",
            "timeInForce": "GTC",
            "type": "LIMIT",
            "side": "BUY",
            "stopPrice": "0.00000000",
            "icebergQty": "0.00000000",
            "time": 1507725176595,
            "updateTime": 1507725176595,
            "isWorking": True,
            "origQuoteOrderQty": "0.00000000",
            "isIsolated": False
        }
        mock_response.data.decode.return_value = json.dumps(sample_order)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the order method
        status, data = MarginTrading.order(
            symbol="BTCUSDT",
            orderId="28",
            isIsolated=False
        )

        # Verify the results
        assert status == 200
        assert data == sample_order
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 28
        assert data["status"] == "FILLED"
        assert data["type"] == "LIMIT"
        assert data["side"] == "BUY"
        assert data["isIsolated"] == False

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "margin/order" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "orderId=28" in args[1]
        assert "isIsolated=false" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_cancel_order_successful_cancellation(self, mock_timeout, mock_pool_manager):
        """Test the cancel_order method successfully cancels an order."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_cancel_response = {
            "symbol": "BTCUSDT",
            "origClientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
            "orderId": 28,
            "orderListId": -1,
            "clientOrderId": "cancelOrder123",
            "price": "20000.00000000",
            "origQty": "5.00000000",
            "executedQty": "0.00000000",
            "cummulativeQuoteQty": "0.00000000",
            "status": "CANCELED",
            "timeInForce": "GTC",
            "type": "LIMIT",
            "side": "BUY",
            "isIsolated": False
        }
        mock_response.data.decode.return_value = json.dumps(sample_cancel_response)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the cancel_order method
        status, data = MarginTrading.cancel_order(
            symbol="BTCUSDT",
            orderId="28",
            newClientOrderId="cancelOrder123",
            isIsolated=False
        )

        # Verify the results
        assert status == 200
        assert data == sample_cancel_response
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 28
        assert data["status"] == "CANCELED"
        assert data["clientOrderId"] == "cancelOrder123"
        assert data["isIsolated"] == False

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "DELETE"
        assert "margin/order" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "orderId=28" in args[1]
        assert "newClientOrderId=cancelOrder123" in args[1]
        assert "isIsolated=false" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_open_orders_retrieve_all_open(self, mock_timeout, mock_pool_manager):
        """Test the open_orders method successfully retrieves all open orders."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_open_orders = [
            {
                "symbol": "BTCUSDT",
                "orderId": 28,
                "orderListId": -1,
                "clientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
                "price": "20000.00000000",
                "origQty": "5.00000000",
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": "NEW",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "BUY",
                "stopPrice": "0.00000000",
                "icebergQty": "0.00000000",
                "time": 1507725176595,
                "updateTime": 1507725176595,
                "isWorking": True,
                "origQuoteOrderQty": "0.00000000",
                "isIsolated": False
            },
            {
                "symbol": "BTCUSDT",
                "orderId": 29,
                "orderListId": -1,
                "clientOrderId": "anotherOrder456",
                "price": "21000.00000000",
                "origQty": "3.00000000",
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": "NEW",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "SELL",
                "stopPrice": "0.00000000",
                "icebergQty": "0.00000000",
                "time": 1507725176595,
                "updateTime": 1507725176595,
                "isWorking": True,
                "origQuoteOrderQty": "0.00000000",
                "isIsolated": True
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_open_orders)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the open_orders method
        status, data = MarginTrading.open_orders(
            symbol="BTCUSDT",
            isIsolated=False
        )

        # Verify the results
        assert status == 200
        assert data == sample_open_orders
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["status"] == "NEW"
        assert data[0]["side"] == "BUY"
        assert data[0]["isIsolated"] == False
        assert data[1]["orderId"] == 29
        assert data[1]["side"] == "SELL"
        assert data[1]["isIsolated"] == True

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "margin/openOrders" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "isIsolated=false" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_new_order_list_oco_order_placement(self, mock_timeout, mock_pool_manager):
        """Test the new_order_list_oco method successfully places an OCO order."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_oco_response = {
            "orderListId": 1,
            "contingencyType": "OCO",
            "listStatusType": "EXEC_STARTED",
            "listOrderStatus": "EXECUTING",
            "listClientOrderId": "OCOList1",
            "transactionTime": 1507725176595,
            "symbol": "BTCUSDT",
            "isIsolated": False,
            "orders": [
                {
                    "symbol": "BTCUSDT",
                    "orderId": 10,
                    "clientOrderId": "limitBuy"
                },
                {
                    "symbol": "BTCUSDT",
                    "orderId": 11,
                    "clientOrderId": "stopLossBuy"
                }
            ],
            "orderReports": [
                {
                    "symbol": "BTCUSDT",
                    "orderId": 10,
                    "orderListId": 1,
                    "clientOrderId": "limitBuy",
                    "transactTime": 1507725176595,
                    "price": "20000.00000000",
                    "origQty": "5.00000000",
                    "executedQty": "0.00000000",
                    "cummulativeQuoteQty": "0.00000000",
                    "status": "NEW",
                    "timeInForce": "GTC",
                    "type": "LIMIT",
                    "side": "BUY",
                    "stopPrice": "0.00000000",
                    "icebergQty": "0.00000000",
                    "workingTime": 1507725176595,
                    "selfTradePreventionMode": "NONE"
                },
                {
                    "symbol": "BTCUSDT",
                    "orderId": 11,
                    "orderListId": 1,
                    "clientOrderId": "stopLossBuy",
                    "transactTime": 1507725176595,
                    "price": "0.00000000",
                    "origQty": "5.00000000",
                    "executedQty": "0.00000000",
                    "cummulativeQuoteQty": "0.00000000",
                    "status": "NEW",
                    "timeInForce": "GTC",
                    "type": "STOP_LOSS",
                    "side": "BUY",
                    "stopPrice": "18000.00000000",
                    "icebergQty": "0.00000000",
                    "workingTime": 1507725176595,
                    "selfTradePreventionMode": "NONE"
                }
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_oco_response)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_order_list_oco method
        status, data = MarginTrading.new_order_list_oco(
            symbol="BTCUSDT",
            side="BUY",
            quantity="5.00000000",
            price="20000.00000000",
            stopPrice="18000.00000000",
            isIsolated=False
        )

        # Verify the results
        assert status == 200
        assert data == sample_oco_response
        assert data["orderListId"] == 1
        assert data["contingencyType"] == "OCO"
        assert data["symbol"] == "BTCUSDT"
        assert data["isIsolated"] == False
        assert len(data["orders"]) == 2
        assert len(data["orderReports"]) == 2

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "margin/order/oco" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "side=BUY" in args[1]
        assert "quantity=5.00000000" in args[1]
        assert "price=20000.00000000" in args[1]
        assert "stopPrice=18000.00000000" in args[1]
        assert "isIsolated=false" in args[1]
        assert "autoRepayAtCancel=true" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_trades_successful_fetch(self, mock_timeout, mock_pool_manager):
        """Test the trades method successfully fetches trade history."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_trades = [
            {
                "id": 1,
                "orderId": 28,
                "symbol": "BTCUSDT",
                "side": "BUY",
                "qty": "5.00000000",
                "price": "20000.00000000",
                "commission": "0.00000000",
                "commissionAsset": "BTC",
                "time": 1507725176595,
                "isBuyer": True,
                "isMaker": False,
                "isBestMatch": True,
                "isIsolated": False
            },
            {
                "id": 2,
                "orderId": 29,
                "symbol": "BTCUSDT",
                "side": "SELL",
                "qty": "3.00000000",
                "price": "21000.00000000",
                "commission": "0.00000000",
                "commissionAsset": "USDT",
                "time": 1507725176596,
                "isBuyer": False,
                "isMaker": True,
                "isBestMatch": True,
                "isIsolated": True
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_trades)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the trades method
        status, data = MarginTrading.trades(
            symbol="BTCUSDT",
            isIsolated=False,
            startTime=1507725176595,
            endTime=1507725176596,
            limit=100
        )

        # Verify the results
        assert status == 200
        assert data == sample_trades
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["side"] == "BUY"
        assert data[0]["isIsolated"] == False
        assert data[1]["side"] == "SELL"
        assert data[1]["isIsolated"] == True

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "margin/myTrades" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "isIsolated=false" in args[1]
        assert "startTime=1507725176595" in args[1]
        assert "endTime=1507725176596" in args[1]
        assert "limit=100" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_all_orders_successful_fetch(self, mock_timeout, mock_pool_manager):
        """Test the all_orders method successfully fetches all orders."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_all_orders = [
            {
                "symbol": "BTCUSDT",
                "orderId": 28,
                "orderListId": -1,
                "clientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
                "price": "20000.00000000",
                "origQty": "5.00000000",
                "executedQty": "5.00000000",
                "cummulativeQuoteQty": "100000.00000000",
                "status": "FILLED",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "BUY",
                "stopPrice": "0.00000000",
                "icebergQty": "0.00000000",
                "time": 1507725176595,
                "updateTime": 1507725176595,
                "isWorking": True,
                "origQuoteOrderQty": "0.00000000",
                "isIsolated": False
            },
            {
                "symbol": "BTCUSDT",
                "orderId": 29,
                "orderListId": -1,
                "clientOrderId": "anotherOrder456",
                "price": "21000.00000000",
                "origQty": "3.00000000",
                "executedQty": "3.00000000",
                "cummulativeQuoteQty": "63000.00000000",
                "status": "FILLED",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "SELL",
                "stopPrice": "0.00000000",
                "icebergQty": "0.00000000",
                "time": 1507725176596,
                "updateTime": 1507725176596,
                "isWorking": False,
                "origQuoteOrderQty": "0.00000000",
                "isIsolated": True
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_all_orders)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the all_orders method
        status, data = MarginTrading.all_orders(
            symbol="BTCUSDT",
            isIsolated=False,
            limit=100
        )

        # Verify the results
        assert status == 200
        assert data == sample_all_orders
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["status"] == "FILLED"
        assert data[0]["side"] == "BUY"
        assert data[0]["isIsolated"] == False
        assert data[1]["side"] == "SELL"
        assert data[1]["isIsolated"] == True

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "margin/allOrders" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "isIsolated=false" in args[1]
        assert "limit=100" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_cancel_all_orders_successful_cancellation(self, mock_timeout, mock_pool_manager):
        """Test the cancel_all_orders method successfully cancels all orders."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_cancel_all_response = [
            {
                "symbol": "BTCUSDT",
                "origClientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
                "orderId": 28,
                "orderListId": -1,
                "clientOrderId": "cancelOrder123",
                "price": "20000.00000000",
                "origQty": "5.00000000",
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": "CANCELED",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "BUY",
                "isIsolated": False
            },
            {
                "symbol": "BTCUSDT",
                "origClientOrderId": "anotherOrder456",
                "orderId": 29,
                "orderListId": -1,
                "clientOrderId": "cancelOrder456",
                "price": "21000.00000000",
                "origQty": "3.00000000",
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": "CANCELED",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "SELL",
                "isIsolated": False
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_cancel_all_response)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the cancel_all_orders method
        status, data = MarginTrading.cancel_all_orders(
            symbol="BTCUSDT",
            isIsolated=False
        )

        # Verify the results
        assert status == 200
        assert data == sample_cancel_all_response
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["status"] == "CANCELED"
        assert data[0]["side"] == "BUY"
        assert data[0]["isIsolated"] == False
        assert data[1]["status"] == "CANCELED"
        assert data[1]["side"] == "SELL"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "DELETE"
        assert "margin/openOrders" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "isIsolated=false" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_new_order_stop_loss_order_placement(self, mock_timeout, mock_pool_manager):
        """Test the new_order method successfully places a STOP_LOSS order."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_stop_loss_order = {
            "symbol": "BTCUSDT",
            "orderId": 30,
            "orderListId": -1,
            "clientOrderId": "stopLossOrder123",
            "transactTime": 1507725176595,
            "price": "0.00000000",
            "origQty": "2.00000000",
            "executedQty": "0.00000000",
            "cummulativeQuoteQty": "0.00000000",
            "status": "NEW",
            "timeInForce": "GTC",
            "type": "STOP_LOSS",
            "side": "SELL",
            "stopPrice": "18000.00000000",
            "isIsolated": False
        }
        mock_response.data.decode.return_value = json.dumps(sample_stop_loss_order)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_order method with STOP_LOSS type
        status, data = MarginTrading.new_order(
            symbol="BTCUSDT",
            side="SELL",
            orderType="STOP_LOSS",
            quantity="2.00000000",
            isIsolated=False,
            stopPrice="18000.00000000"
        )

        # Verify the results
        assert status == 200
        assert data == sample_stop_loss_order
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 30
        assert data["type"] == "STOP_LOSS"
        assert data["side"] == "SELL"
        assert data["stopPrice"] == "18000.00000000"
        assert data["status"] == "NEW"
        assert data["isIsolated"] == False

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "margin/order" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "side=SELL" in args[1]
        assert "type=STOP_LOSS" in args[1]
        assert "quantity=2.00000000" in args[1]
        assert "stopPrice=18000.00000000" in args[1]
        assert "isIsolated=false" in args[1]
        assert "autoRepayAtCancel=true" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]