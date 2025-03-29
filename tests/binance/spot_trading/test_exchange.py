import json
import pytest
from unittest.mock import patch, MagicMock

from binance_api.binance.spot_trading.exchange import Exchange
from binance_api.errors import APIError

#TODO: Understand unit testing code, how this is evaluating the API calls? Understand how to use it for mocking order's reponses.
class TestExchange:
    """Test suite for the Exchange class."""

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_ping_success(self, mock_timeout, mock_pool_manager):
        """Test the ping method successfully connects to the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '{}'

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the ping method
        status, data = Exchange.ping()

        # Verify the results
        assert status == 200
        assert data == {}

        # Verify the mock was called correctly with the expected URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/ping" in call_args[1]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_time_success(self, mock_timeout, mock_pool_manager):
        """Test the time method successfully retrieves server time from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '{"serverTime": 1565246363776}'

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the time method
        status, data = Exchange.time()

        # Verify the results
        assert status == 200
        assert data == {"serverTime": 1565246363776}

        # Verify the mock was called correctly with the expected URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/time" in call_args[1]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_info_success(self, mock_timeout, mock_pool_manager):
        """Test the info method successfully retrieves exchange information from the Binance API."""
        # Set up mock response with sample exchange info
        mock_response = MagicMock()
        mock_response.status = 200
        sample_exchange_info = {
            "timezone": "UTC",
            "serverTime": 1565246363776,
            "rateLimits": [
                {
                    "rateLimitType": "REQUEST_WEIGHT",
                    "interval": "MINUTE",
                    "intervalNum": 1,
                    "limit": 1200
                }
            ],
            "symbols": [
                {
                    "symbol": "BTCUSDT",
                    "status": "TRADING",
                    "baseAsset": "BTC",
                    "quoteAsset": "USDT"
                }
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_exchange_info)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the info method
        status, data = Exchange.info()

        # Verify the results
        assert status == 200
        assert data == sample_exchange_info
        assert data["timezone"] == "UTC"
        assert "symbols" in data
        assert data["symbols"][0]["symbol"] == "BTCUSDT"

        # Verify the mock was called correctly with the expected URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/exchangeInfo" in call_args[1]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_api_error_handling(self, mock_timeout, mock_pool_manager):
        """Test that API errors are properly handled in Exchange methods."""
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

        # Test that APIError is raised when calling the info method
        with pytest.raises(APIError) as excinfo:
            Exchange.info()

        # Verify the error details
        assert excinfo.value.status == 400
        assert excinfo.value.message == "Invalid symbol"

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_network_error_handling(self, mock_timeout, mock_pool_manager):
        """Test that network errors are properly handled in Exchange methods."""
        # Configure the mock pool manager to raise a ConnectionError
        mock_http = MagicMock()
        mock_http.request.side_effect = ConnectionError("Connection failed")
        mock_pool_manager.return_value = mock_http

        # Test that ConnectionError is raised when calling the ping method
        with pytest.raises(ConnectionError) as excinfo:
            Exchange.ping()

        # Verify the error message - the base class wraps the original error
        # with a new message "API connection failed"
        assert "API connection failed" in str(excinfo.value)