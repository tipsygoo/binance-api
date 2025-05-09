import os
import json
import pytest
from unittest.mock import patch, MagicMock

from binance_api.binance.trading.margin_trading.market import MarginMarket
from binance_api.errors import APIError


class TestMarginMarket:
    """Test suite for the MarginMarket class."""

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
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_cross_margin_collateral_ratio_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the cross_margin_collateral_ratio method successfully retrieves collateral ratio data from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "collateralCoin": "BTC",
                "marginCoin": "USDT",
                "collateralRatio": "0.9"
            },
            {
                "collateralCoin": "ETH",
                "marginCoin": "USDT",
                "collateralRatio": "0.8"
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

        # Call the cross_margin_collateral_ratio method
        status, data = MarginMarket.cross_margin_collateral_ratio()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["collateralCoin"] == "BTC"
        assert data[0]["marginCoin"] == "USDT"
        assert data[0]["collateralRatio"] == "0.9"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/crossMarginCollateralRatio" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_all_cross_margin_pairs_without_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the all_cross_margin_pairs method successfully retrieves all cross margin pairs from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "id": 1,
                "symbol": "BTCUSDT",
                "base": "BTC",
                "quote": "USDT",
                "isMarginTrade": True,
                "isBuyAllowed": True,
                "isSellAllowed": True
            },
            {
                "id": 2,
                "symbol": "ETHUSDT",
                "base": "ETH",
                "quote": "USDT",
                "isMarginTrade": True,
                "isBuyAllowed": True,
                "isSellAllowed": True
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

        # Call the all_cross_margin_pairs method without symbol
        status, data = MarginMarket.all_cross_margin_pairs()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[1]["symbol"] == "ETHUSDT"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/allPairs" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_all_cross_margin_pairs_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the all_cross_margin_pairs method successfully retrieves specific cross margin pair from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "id": 1,
            "symbol": "BTCUSDT",
            "base": "BTC",
            "quote": "USDT",
            "isMarginTrade": True,
            "isBuyAllowed": True,
            "isSellAllowed": True
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the all_cross_margin_pairs method with symbol
        status, data = MarginMarket.all_cross_margin_pairs(symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["symbol"] == "BTCUSDT"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/allPairs" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_api_error_handling(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test that API errors are properly handled in MarginMarket methods."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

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

        # Test that APIError is raised when calling with an invalid symbol
        with pytest.raises(APIError) as excinfo:
            MarginMarket.all_cross_margin_pairs(symbol="INVALID-SYMBOL")

        # Verify the error details
        assert excinfo.value.status == 400
        assert excinfo.value.message == "Invalid symbol"

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_connection_error_handling(self, mock_timeout, mock_pool_manager):
        """Test that connection errors are properly handled in MarginMarket methods."""
        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager to raise a ConnectionError
        mock_http = MagicMock()
        mock_http.request.side_effect = ConnectionError("Connection failed")
        mock_pool_manager.return_value = mock_http

        # Test that ConnectionError is raised and properly handled
        with pytest.raises(ConnectionError) as excinfo:
            MarginMarket.cross_margin_collateral_ratio()

        # Verify the error message
        assert "API connection failed" in str(excinfo.value)