import os
import json
from unittest.mock import patch, MagicMock

from binance_api.binance.trading.spot_trading.trading import SpotTrading


class TestSpotTrading:
    """Test suite for the Trading class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Mock environment variables
        self.mock_env = {
            "BINANCE_API": "api/v3",
            "BINANCE_SAPI": "sapi/v1",
            "BINANCE_API_BASE_URL": "api.binance.com",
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
    def test_new_order_success(self, mock_timeout, mock_pool_manager):
        """Test the new order successfully places an order in the trading engine."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_new_order = {
            "symbol": "BTCUSDT",
            "orderId": 28,
            "orderListId": -1,
            "clientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
            "transactTime": 1507725176595,
            "price": "0.00001234",
            "origQty": "10.00000000",
            "executedQty": "10.00000000",
            "origQuoteOrderQty": "0.000000",
            "cummulativeQuoteQty": "10.00000000",
            "status": "FILLED",
            "timeInForce": "GTC",
            "type": "LIMIT",
            "side": "SELL",
            "workingTime": 1507725176595,
            "selfTradePreventionMode": "NONE"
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
        status, data = SpotTrading.new_order("BTCUSDT", "SELL", "LIMIT", "10.00000000", "0.00001234")

        # Verify the results
        assert status == 200
        assert data == sample_new_order
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 28
        assert data["type"] == "LIMIT"
        assert data["side"] == "SELL"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert f"https://{SpotTrading.BASE_URL}/{SpotTrading.API}/order" in args[1]

        # Check if payload is in the URL or in a separate parameter
        # if len(args) > 2:
        #     # Payload is a separate parameter
        #     assert "symbol=BTCUSDT" in args[2]
        #     assert "side=SELL" in args[2]
        #     assert "type=LIMIT" in args[2]
        #     assert "quantity=10.00000000" in args[2]
        #     assert "price=0.00001234" in args[2]
        #     assert "timeInForce=GTC" in args[2]
        # else:
        # Payload is part of the URL
        assert "symbol=BTCUSDT" in args[1]
        assert "side=SELL" in args[1]
        assert "type=LIMIT" in args[1]
        assert "quantity=10.00000000" in args[1]
        assert "price=0.00001234" in args[1]
        assert "timeInForce=GTC" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_test_new_order(self, mock_timeout, mock_pool_manager):
        """Test the test_new_order method successfully validates an order without placing it."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '{}'  # Test endpoint typically returns empty JSON

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the test_new_order method
        status, data = SpotTrading.test_new_order(
            "BTCUSDT", "BUY", "MARKET", "5.00000000",
            computeCommissionRates=False
        )

        # Verify the results
        assert status == 200
        assert data == {}

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert f"https://{SpotTrading.BASE_URL}/{SpotTrading.API}/order/test" in args[1]

        # Check if payload is in the URL or in a separate parameter
        # if len(args) > 2:
        #     # Payload is a separate parameter
        #     assert "symbol=BTCUSDT" in args[2]
        #     assert "side=BUY" in args[2]
        #     assert "type=MARKET" in args[2]
        #     assert "quantity=5.00000000" in args[2]
        #     assert "timeInForce" not in args[2]
        #     assert "computeCommissionRates=false" in args[2]
        # else:
        # Payload is part of the URL
        assert "symbol=BTCUSDT" in args[1]
        assert "side=BUY" in args[1]
        assert "type=MARKET" in args[1]
        assert "quantity=5.00000000" in args[1]
        assert "timeInForce" not in args[1]
        assert "computeCommissionRates=false" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_order(self, mock_timeout, mock_pool_manager):
        """Test the order method successfully retrieves order status."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_order = {
            "symbol": "BTCUSDT",
            "orderId": 1,
            "orderListId": -1,
            "clientOrderId": "myOrder1",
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
            "time": 1499827319559,
            "updateTime": 1499827319559,
            "isWorking": True,
            "origQuoteOrderQty": "0.00000000"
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
        status, data = SpotTrading.order("BTCUSDT", orderId="1")

        # Verify the results
        assert status == 200
        assert data == sample_order
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 1
        assert data["status"] == "FILLED"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "order" in args[1]  # Fixed: removed "/test"
        assert "symbol=BTCUSDT" in args[1]
        assert "orderId=1" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_cancel_order(self, mock_timeout, mock_pool_manager):
        """Test the cancel_order method successfully cancels an active order."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_cancel_response = {
            "symbol": "BTCUSDT",
            "origClientOrderId": "myOrder1",
            "orderId": 4,
            "orderListId": -1,
            "clientOrderId": "cancelMyOrder1",
            "price": "20000.00000000",
            "origQty": "5.00000000",
            "executedQty": "0.00000000",
            "cummulativeQuoteQty": "0.00000000",
            "status": "CANCELED",
            "timeInForce": "GTC",
            "type": "LIMIT",
            "side": "BUY"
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
        status, data = SpotTrading.cancel_order(
            "BTCUSDT", 
            orderId="4", 
            newClientOrderId="cancelMyOrder1"
        )

        # Verify the results
        assert status == 200
        assert data == sample_cancel_response
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 4
        assert data["status"] == "CANCELED"
        assert data["clientOrderId"] == "cancelMyOrder1"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "DELETE"
        assert "order" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "orderId=4" in args[1]
        assert "newClientOrderId=cancelMyOrder1" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_open_orders(self, mock_timeout, mock_pool_manager):
        """Test the open_orders method successfully retrieves all open orders."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_open_orders = [
            {
                "symbol": "BTCUSDT",
                "orderId": 1,
                "orderListId": -1,
                "clientOrderId": "myOrder1",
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
                "time": 1499827319559,
                "updateTime": 1499827319559,
                "isWorking": True,
                "origQuoteOrderQty": "0.00000000"
            },
            {
                "symbol": "BTCUSDT",
                "orderId": 2,
                "orderListId": -1,
                "clientOrderId": "myOrder2",
                "price": "21000.00000000",
                "origQty": "3.00000000",
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": "NEW",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "BUY",
                "stopPrice": "0.00000000",
                "icebergQty": "0.00000000",
                "time": 1499827319559,
                "updateTime": 1499827319559,
                "isWorking": True,
                "origQuoteOrderQty": "0.00000000"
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
        status, data = SpotTrading.open_orders("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_open_orders
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["status"] == "NEW"
        assert data[1]["orderId"] == 2

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "openOrders" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_new_order_list_oco(self, mock_timeout, mock_pool_manager):
        """Test the new_order_list_oco method successfully creates an OCO order pair."""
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
                    "price": "19000.00000000",
                    "origQty": "1.00000000",
                    "executedQty": "0.00000000",
                    "cummulativeQuoteQty": "0.00000000",
                    "status": "NEW",
                    "timeInForce": "GTC",
                    "type": "LIMIT",
                    "side": "BUY",
                    "stopPrice": "0.00000000"
                },
                {
                    "symbol": "BTCUSDT",
                    "orderId": 11,
                    "orderListId": 1,
                    "clientOrderId": "stopLossBuy",
                    "transactTime": 1507725176595,
                    "price": "0.00000000",
                    "origQty": "1.00000000",
                    "executedQty": "0.00000000",
                    "cummulativeQuoteQty": "0.00000000",
                    "status": "NEW",
                    "timeInForce": "GTC",
                    "type": "STOP_LOSS",
                    "side": "BUY",
                    "stopPrice": "21000.00000000"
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
        status, data = SpotTrading.new_order_list_oco(
            "BTCUSDT", 
            "BUY", 
            "1.00000000", 
            "LIMIT", 
            "STOP_LOSS", 
            abovePrice="19000.00000000", 
            belowPrice="21000.00000000",
            listClientOrderId="OCOList1"
        )

        # Verify the results
        assert status == 200
        assert data == sample_oco_response
        assert data["orderListId"] == 1
        assert data["contingencyType"] == "OCO"
        assert len(data["orders"]) == 2

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "orderList" in args[1]

        # Check if payload is in the URL or in a separate parameter # TODO remove these conditions
        # if len(args) > 2:
        #     # Payload is a separate parameter
        #     assert "symbol=BTCUSDT" in args[2]
        #     assert "side=BUY" in args[2]
        #     assert "quantity=1.00000000" in args[2]
        # else:
        # Payload is part of the URL
        assert "symbol=BTCUSDT" in args[1]
        assert "side=BUY" in args[1]
        assert "quantity=1.00000000" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_order_list(self, mock_timeout, mock_pool_manager):
        """Test the order_list method successfully retrieves an order list."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_order_list = {
            "orderListId": 1,
            "contingencyType": "OCO",
            "listStatusType": "EXEC_STARTED",
            "listOrderStatus": "EXECUTING",
            "listClientOrderId": "OCOList1",
            "transactionTime": 1507725176595,
            "symbol": "BTCUSDT",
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
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_order_list)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the order_list method
        status, data = SpotTrading.order_list(orderListId="1")

        # Verify the results
        assert status == 200
        assert data == sample_order_list
        assert data["orderListId"] == 1
        assert data["contingencyType"] == "OCO"
        assert len(data["orders"]) == 2

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "orderList" in args[1]
        assert "orderListId=1" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_new_sor_order(self, mock_timeout, mock_pool_manager):
        """Test the new_sor_order method successfully places an order using smart order routing."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_sor_order = {
            "symbol": "BTCUSDT",
            "orderId": 28,
            "orderListId": -1,
            "clientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
            "transactTime": 1507725176595,
            "price": "0.00001234",
            "origQty": "10.00000000",
            "executedQty": "10.00000000",
            "origQuoteOrderQty": "0.000000",
            "cummulativeQuoteQty": "10.00000000",
            "status": "FILLED",
            "timeInForce": "GTC",
            "type": "LIMIT",
            "side": "SELL",
            "workingTime": 1507725176595,
            "selfTradePreventionMode": "NONE",
            "fills": [
                {
                    "matchType": "ONE_PARTY_TRADE_REPORT",
                    "price": "0.00001234",
                    "qty": "10.00000000",
                    "commission": "0.00000000",
                    "commissionAsset": "BTC",
                    "tradeId": 1,
                    "allocId": 1
                }
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_sor_order)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_sor_order method
        status, data = SpotTrading.new_sor_order(
            "BTCUSDT", 
            "SELL", 
            "LIMIT", 
            "10.00000000", 
            "0.00001234"
        )

        # Verify the results
        assert status == 200
        assert data == sample_sor_order
        assert data["symbol"] == "BTCUSDT"
        assert data["orderId"] == 28
        assert data["type"] == "LIMIT"
        assert data["side"] == "SELL"
        assert len(data["fills"]) == 1

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "sor/order" in args[1]
        
        # Check if payload is in the URL or in a separate parameter
        # if len(args) > 2:
        #     # Payload is a separate parameter
        #     assert "symbol=BTCUSDT" in args[2]
        #     assert "side=SELL" in args[2]
        #     assert "type=LIMIT" in args[2]
        #     assert "quantity=10.00000000" in args[2]
        #     assert "price=0.00001234" in args[2]
        # else:
        # Payload is part of the URL
        assert "symbol=BTCUSDT" in args[1]
        assert "side=SELL" in args[1]
        assert "type=LIMIT" in args[1]
        assert "quantity=10.00000000" in args[1]
        assert "price=0.00001234" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]