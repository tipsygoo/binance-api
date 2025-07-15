import os
import json
from unittest.mock import patch, MagicMock

from binance_api.client.trading.margin_trading.exchange import MarginExchange


class TestMarginExchange:
    """Test suite for the MarginExchange class."""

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
    def test_small_liability_convert_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the small_liability_convert method successfully converts assets to BNB."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "tranId": 100000001,
            "serviceChargeAmount": "0.00000001",
            "amount": "0.00000001",
            "operateTime": "2022-03-25 13:51:11",
            "transferedAmount": "0.00000001",
            "fromAsset": "BTC"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the small_liability_convert method
        status, data = MarginExchange.small_liability_convert(assetNames=["BTC", "ETH"])

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["tranId"] == 100000001
        assert data["fromAsset"] == "BTC"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/margin/exchange-small-liability" in args[1]
        assert 'assetNames=["BTC","ETH"]' in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_small_liability_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the small_liability method successfully retrieves list of small liabilities."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "asset": "BTC",
                "interest": "0.00000001",
                "principal": "0.00000001",
                "liabilityOfBtc": "0.00000001"
            },
            {
                "asset": "ETH",
                "interest": "0.00000002",
                "principal": "0.00000002",
                "liabilityOfBtc": "0.00000002"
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

        # Call the small_liability method
        status, data = MarginExchange.small_liability()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["asset"] == "BTC"
        assert data[1]["asset"] == "ETH"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/exchange-small-liability" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_small_liability_history_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the small_liability_history method successfully retrieves conversion history."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "total": 1,
            "rows": [
                {
                    "asset": "BTC",
                    "amount": "0.00000001",
                    "targetAsset": "BNB",
                    "targetAmount": "0.00000001",
                    "bizType": "EXCHANGE_SMALL_LIABILITY",
                    "timestamp": 1499827319559
                }
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the small_liability_history method
        status, data = MarginExchange.small_liability_history()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["total"] == 1
        assert len(data["rows"]) == 1
        assert data["rows"][0]["asset"] == "BTC"
        assert data["rows"][0]["targetAsset"] == "BNB"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/exchange-small-liability-history" in args[1]
        assert "current=1" in args[1]
        assert "size=10" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_small_liability_convert_empty_asset_list(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the small_liability_convert method with empty asset list."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "tranId": 100000001,
            "serviceChargeAmount": "0.00000001",
            "amount": "0.00000001",
            "operateTime": "2022-03-25 13:51:11",
            "transferedAmount": "0.00000001",
            "fromAsset": "BTC"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the small_liability_convert method with empty list
        status, data = MarginExchange.small_liability_convert(assetNames=[])

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/margin/exchange-small-liability" in args[1]
        # The original code has a bug - it passes the empty list as-is instead of formatting it
        assert "assetNames=[]" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_small_liability_convert_case_conversion(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the small_liability_convert method properly converts asset names to uppercase."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "tranId": 100000001,
            "serviceChargeAmount": "0.00000001",
            "amount": "0.00000001",
            "operateTime": "2022-03-25 13:51:11",
            "transferedAmount": "0.00000001",
            "fromAsset": "BTC"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the small_liability_convert method with lowercase asset names
        status, data = MarginExchange.small_liability_convert(assetNames=["btc", "eth"])

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with uppercase asset names
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/margin/exchange-small-liability" in args[1]
        assert 'assetNames=["BTC","ETH"]' in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]