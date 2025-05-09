import os
import json
import pytest
from unittest.mock import patch, MagicMock

from binance_api.binance.trading.spot_trading.account import SpotAccount
from binance_api.errors import APIError

class TestSpotAccount:
    """Test suite for the SpotAccount class."""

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
    def test_account_success(self, mock_timeout, mock_pool_manager):
        """Test the account method successfully retrieves account information from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_account_info = {
            "makerCommission": 15,
            "takerCommission": 15,
            "buyerCommission": 0,
            "sellerCommission": 0,
            "canTrade": True,
            "canWithdraw": True,
            "canDeposit": True,
            "updateTime": 123456789,
            "accountType": "SPOT",
            "balances": [
                {
                    "asset": "BTC",
                    "free": "0.00000000",
                    "locked": "0.00000000"
                },
                {
                    "asset": "ETH",
                    "free": "0.10000000",
                    "locked": "0.00000000"
                }
            ],
            "permissions": ["SPOT"]
        }
        mock_response.data.decode.return_value = json.dumps(sample_account_info)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the account method
        status, data = SpotAccount.account()

        # Verify the results
        assert status == 200
        assert data == sample_account_info
        assert data["accountType"] == "SPOT"
        assert len(data["balances"]) == 2
        assert data["balances"][0]["asset"] == "BTC"
        assert data["balances"][1]["asset"] == "ETH"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/account" in args[1]
        assert "omitZeroBalances=true" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_trade_list_success(self, mock_timeout, mock_pool_manager):
        """Test the trade_list method successfully retrieves trade information from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_trades = [
            {
                "id": 28457,
                "orderId": 100234,
                "price": "4.00000100",
                "qty": "12.00000000",
                "quoteQty": "48.000012",
                "commission": "0.00001000",
                "commissionAsset": "BTC",
                "time": 1499865549590,
                "isBuyer": True,
                "isMaker": False,
                "isBestMatch": True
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

        # Call the trade_list method
        # Note: Using SpotAccount directly since it's not a class method but an instance method
        # that's incorrectly defined with 'cls' parameter
        status, data = SpotAccount.trade_list("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_trades
        assert len(data) == 1
        assert data[0]["id"] == 28457
        assert data[0]["price"] == "4.00000100"
        assert data[0]["commissionAsset"] == "BTC"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/myTrades" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "limit=500" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_unfilled_order_count_success(self, mock_timeout, mock_pool_manager):
        """Test the unfilled_order_count method successfully retrieves unfilled order count from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_unfilled_orders = [
            {
                "rateLimitType": "ORDERS",
                "interval": "SECOND",
                "intervalNum": 10,
                "limit": 50,
                "count": 0
            },
            {
                "rateLimitType": "ORDERS",
                "interval": "DAY",
                "intervalNum": 1,
                "limit": 160000,
                "count": 0
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_unfilled_orders)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the unfilled_order_count method
        status, data = SpotAccount.unfilled_order_count()

        # Verify the results
        assert status == 200
        assert data == sample_unfilled_orders
        assert len(data) == 2
        assert data[0]["rateLimitType"] == "ORDERS"
        assert data[0]["interval"] == "SECOND"
        assert data[1]["interval"] == "DAY"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/rateLimit/order" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_prevented_matches_success(self, mock_timeout, mock_pool_manager):
        """Test the prevented_matches method successfully retrieves prevented matches from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_prevented_matches = [
            {
                "preventedMatchId": 1,
                "takerOrderId": 5,
                "makerOrderId": 6,
                "tradeGroupId": 1,
                "selfTradePreventionMode": "EXPIRE_MAKER",
                "price": "0.0001",
                "makerPreventedQuantity": "1.000000",
                "transactTime": 1649729630037
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_prevented_matches)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the prevented_matches method
        status, data = SpotAccount.prevented_matches("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_prevented_matches
        assert len(data) == 1
        assert data[0]["preventedMatchId"] == 1
        assert data[0]["selfTradePreventionMode"] == "EXPIRE_MAKER"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/myPreventedMatches" in args[1]  # This URL seems incorrect in the implementation
        assert "symbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_allocations_success(self, mock_timeout, mock_pool_manager):
        """Test the allocations method successfully retrieves allocations from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_allocations = [
            {
                "allocationId": 1,
                "orderId": 1,
                "symbol": "BTCUSDT",
                "side": "BUY",
                "price": "23416.10000000",
                "executedQty": "0.00041000",
                "executedQuoteQty": "9.60060100",
                "commissionRate": "0.00075000",
                "commission": "0.00720045",
                "commissionAsset": "USDT",
                "maker": False,
                "tradeTime": 1662633203289
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_allocations)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the allocations method
        status, data = SpotAccount.allocations("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_allocations
        assert len(data) == 1
        assert data[0]["allocationId"] == 1
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["commissionAsset"] == "USDT"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/myAllocations" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "limit=500" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_commision_rates_success(self, mock_timeout, mock_pool_manager):
        """Test the commision_rates method successfully retrieves commission rates from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_commission_rates = {
            "symbol": "BTCUSDT",
            "standardCommission": {
                "maker": "0.00075000",
                "taker": "0.00075000",
                "buyer": "0.00000000",
                "seller": "0.00000000"
            },
            "taxCommission": {
                "maker": "0.00075000",
                "taker": "0.00075000",
                "buyer": "0.00000000",
                "seller": "0.00000000"
            },
            "discount": {
                "enabledForSpotAccount": True,
                "enabledForSymbol": True,
                "discountAsset": "BNB",
                "discount": "0.25000000"
            }
        }
        mock_response.data.decode.return_value = json.dumps(sample_commission_rates)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the commision_rates method
        status, data = SpotAccount.commision_rates("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_commission_rates
        assert data["symbol"] == "BTCUSDT"
        assert "standardCommission" in data
        assert "taxCommission" in data
        assert "discount" in data
        assert data["discount"]["discountAsset"] == "BNB"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/account/commission" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_api_error_handling(self, mock_timeout, mock_pool_manager):
        """Test that API errors are properly handled in SpotAccount methods."""
        # Set up mock response with an error
        mock_response = MagicMock()
        mock_response.status = 400
        mock_response.data.decode.return_value = '{"code": -1121, "msg": "Invalid symbol"}'

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Test that APIError is raised when calling the commision_rates method with an invalid symbol
        with pytest.raises(APIError) as excinfo:
            SpotAccount.commision_rates("INVALID-SYMBOL")

        # Verify the error details
        assert excinfo.value.status == 400
        assert excinfo.value.message == "Invalid symbol"

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_network_error_handling(self, mock_timeout, mock_pool_manager):
        """Test that network errors are properly handled in SpotAccount methods."""
        # Configure the mock pool manager to raise a ConnectionError
        mock_http = MagicMock()
        mock_http.request.side_effect = ConnectionError("Connection failed")
        mock_pool_manager.return_value = mock_http

        # Test that ConnectionError is raised when calling the account method
        with pytest.raises(ConnectionError) as excinfo:
            SpotAccount.account()
        
        # Verify the error message - the base class wraps the original error
        # with a new message "API connection failed"
        assert "API connection failed" in str(excinfo.value)