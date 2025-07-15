import os
import json

from unittest.mock import patch, MagicMock

from binance_api.client.trading.margin_trading.operations import MarginOperations


class TestMarginOperations:
    """Test suite for the MarginOperations class."""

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
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_next_hourly_interest_rate_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the next_hourly_interest_rate method successfully retrieves interest rates from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "asset": "BTC",
                "nextHourlyInterestRate": "0.00000600"
            },
            {
                "asset": "ETH",
                "nextHourlyInterestRate": "0.00000800"
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the next_hourly_interest_rate method
        status, data = MarginOperations.next_hourly_interest_rate(assets=["BTC", "ETH"], isIsolated=False)

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["asset"] == "BTC"
        assert data[0]["nextHourlyInterestRate"] == "0.00000600"
        assert data[1]["asset"] == "ETH"
        assert data[1]["nextHourlyInterestRate"] == "0.00000800"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/next-hourly-interest-rate" in args[1]
        assert "assets=BTC,ETH" in args[1]
        assert "isIsolated=false" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_interest_history_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the interest_history method successfully retrieves interest history from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "rows": [
                {
                    "isolatedSymbol": "BTCUSDT",
                    "asset": "BTC",
                    "interest": "0.00000001",
                    "interestAccuredTime": 1566813600000,
                    "interestRate": "0.00000100",
                    "principal": "0.00000010",
                    "type": "PERIODIC"
                }
            ],
            "total": 1
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the interest_history method
        status, data = MarginOperations.interest_history(asset="BTC", isolatedSymbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["total"] == 1
        assert data["rows"][0]["asset"] == "BTC"
        assert data["rows"][0]["isolatedSymbol"] == "BTCUSDT"
        assert data["rows"][0]["type"] == "PERIODIC"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/interestHistory" in args[1]
        assert "asset=BTC" in args[1]
        assert "isolatedSymbol=BTCUSDT" in args[1]
        assert "current=1" in args[1]
        assert "size=10" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_borrow_repay_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the borrow_repay method successfully executes a borrow transaction with the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "tranId": 100000001
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the borrow_repay method
        status, data = MarginOperations.borrow_repay(asset="BTC", amount="0.1", transactionType="BORROW")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["tranId"] == 100000001

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/margin/borrow-repay" in args[1]
        assert "asset=BTC" in args[1]
        assert "amount=0.1" in args[1]
        assert "type=BORROW" in args[1]
        assert "isIsolated=false" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_borrow_repay_history_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the borrow_repay_history method successfully retrieves borrow history from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "rows": [
                {
                    "isolatedSymbol": "BTCUSDT",
                    "txId": 12345,
                    "asset": "BTC",
                    "principal": "0.10000000",
                    "timestamp": 1566813600000,
                    "status": "CONFIRMED"
                }
            ],
            "total": 1
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the borrow_repay_history method
        status, data = MarginOperations.borrow_repay_history(transactionType="BORROW", asset="BTC", txId="12345")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["total"] == 1
        assert data["rows"][0]["asset"] == "BTC"
        assert data["rows"][0]["txId"] == 12345
        assert data["rows"][0]["status"] == "CONFIRMED"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/borrow-repay" in args[1]
        assert "type=BORROW" in args[1]
        assert "asset=BTC" in args[1]
        assert "txId=12345" in args[1]
        assert "current=1" in args[1]
        assert "size=10" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_interest_rate_history_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the interest_rate_history method successfully retrieves interest rate history from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "asset": "BTC",
                "dailyInterestRate": "0.00025000",
                "timestamp": 1566813600000,
                "vipLevel": 1
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the interest_rate_history method
        status, data = MarginOperations.interest_rate_history(asset="BTC", vipLevel=1)

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 1
        assert data[0]["asset"] == "BTC"
        assert data[0]["dailyInterestRate"] == "0.00025000"
        assert data[0]["vipLevel"] == 1

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/interestRateHistory" in args[1]
        assert "asset=BTC" in args[1]
        assert "vipLevel=1" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_max_borrowable_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the max_borrowable method successfully retrieves maximum borrowable amount from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "amount": "1.69248805",
            "borrowLimit": "60"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the max_borrowable method
        status, data = MarginOperations.max_borrowable(asset="BTC", isolatedSymbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["amount"] == "1.69248805"
        assert data["borrowLimit"] == "60"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/maxBorrowable" in args[1]
        assert "asset=BTC" in args[1]
        assert "isolatedSymbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_transfer_history_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the transfer_history method successfully retrieves transfer history from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "rows": [
                {
                    "amount": "0.10000000",
                    "asset": "BTC",
                    "status": "CONFIRMED",
                    "timestamp": 1566813600000,
                    "txId": 12345,
                    "type": "ROLL_IN"
                }
            ],
            "total": 1
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the transfer_history method
        status, data = MarginOperations.transfer_history(asset="BTC", transferType="ROLL_IN")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["total"] == 1
        assert data["rows"][0]["asset"] == "BTC"
        assert data["rows"][0]["type"] == "ROLL_IN"
        assert data["rows"][0]["status"] == "CONFIRMED"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/transfer" in args[1]
        assert "asset=BTC" in args[1]
        assert "transferType=ROLL_IN" in args[1]
        assert "current=1" in args[1]
        assert "size=10" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_max_transferable_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the max_transferable method successfully retrieves maximum transferable amount from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "amount": "3.59498107",
            "transferLimit": "4.18726389"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the max_transferable method
        status, data = MarginOperations.max_transferable(asset="BTC", isolatedSymbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["amount"] == "3.59498107"
        assert data["transferLimit"] == "4.18726389"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/maxTransferable" in args[1]
        assert "asset=BTC" in args[1]
        assert "isolatedSymbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]