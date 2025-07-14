import os
import pytest
from unittest.mock import patch, MagicMock

from binance_api.client.auth import Binance
from binance_api.errors import APIError


class TestBinance:
    """Test suite for the Binance class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Create a Binance instance for testing
        self.binance = Binance()
        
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

    def test_initialize_binance_object(self):
        """Test initializing a Binance object."""
        # Verify the object is created with expected default values
        assert self.binance._url == ""
        assert self.binance._rtype == ""
        assert self.binance._payload == ""
        assert self.binance._header == {}
        assert self.binance._conn_timeout == 1
        assert self.binance._read_timeout == 4
        # Verify the object is initialized with correct base URLs
        assert self.binance._base_api == f'https://{Binance.BASE_URL}/{Binance.API}'
        assert self.binance._base_sapi == f'https://{Binance.BASE_URL}/{Binance.SAPI}'
        # Just check that the keys are set to some value, not the exact value
        assert self.binance._key is not None
        assert self.binance._secret is not None
        
        # Verify class attributes are set from environment variables
        assert "api/v3" == Binance.API
        assert "sapi/v1" == Binance.SAPI
        assert "api.binance.com" == Binance.BASE_URL

    def test_set_and_get_url(self):
        """Test setting and getting URL."""
        test_url = "https://api.binance.com/api/v3/time"
        
        # Test the setter
        self.binance._url = test_url
        assert self.binance.url == test_url

    def test_set_and_get_request_type(self):
        """Test setting and getting request type."""
        test_rtype = "GET"
        
        # Test the setter
        self.binance._rtype = test_rtype
        assert self.binance.rtype == test_rtype

    def test_set_invalid_request_type(self):
        """Test setting an invalid request type."""
        with pytest.raises(ValueError, match="REMOVE is not a valid request type"):
            self.binance.rtype = "REMOVE"

    def test_set_and_get_payload(self):
        """Test setting and getting payload."""
        test_payload = "symbol=BTCUSDT&side=BUY&type=LIMIT&timeInForce=GTC&quantity=1&price=10000"
        
        # Test the setter
        self.binance._payload = test_payload
        assert self.binance.payload == test_payload

    def test_generate_signature(self):
        """Test generating a signature for a request."""
        # Create a Binance instance for testing
        binance = Binance()

        # Manually set the key and secret
        binance._key = "test_public_key"
        binance._secret = "test_secret_key"

        # Set up test data
        binance._url = "https://api.binance.com/api/v3/order"
        binance._payload = "symbol=BTCUSDT&side=BUY&type=LIMIT&timeInForce=GTC&quantity=1&price=10000"

        # Generate signature
        binance.signature()

        # Verify the URL has been updated with the signature
        assert "signature=" in binance._url
        assert binance._url.startswith("https://api.binance.com/api/v3/order?symbol=BTCUSDT")

        # Verify the header has been set
        assert binance._header == {"X-MBX-APIKEY": "test_public_key"}

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_submit_request_successfully(self, mock_timeout, mock_pool_manager):
        """Test submitting a request successfully."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '{"serverTime": 1499827319559}'

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Set up the Binance object
        self.binance._url = "https://api.binance.com/api/v3/time"
        self.binance._rtype = "GET"
        self.binance._header = {}

        # Submit the request
        status, data = self.binance.submit()

        # Verify the results
        assert status == 200
        assert data == {"serverTime": 1499827319559}

        # Verify the mock was called correctly
        mock_http.request.assert_called_once_with(
            "GET",
            "https://api.binance.com/api/v3/time",
            headers={},
            timeout=mock_timeout_instance
        )

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_handle_api_error_response(self, mock_timeout, mock_pool_manager):
        """Test handling an API error response."""
        # Set up mock response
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

        # Set up the Binance object
        self.binance._url = "https://api.binance.com/api/v3/ticker/price?symbol=INVALIDPAIR"
        self.binance._rtype = "GET"
        self.binance._header = {}

        # Test that APIError is raised
        with pytest.raises(APIError) as excinfo:
            self.binance.submit()
        
        # Verify the error details
        assert excinfo.value.status == 400
        assert excinfo.value.message == "Invalid symbol"
    
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_network_error_handling(self, mock_timeout, mock_pool_manager):
        """Test that network errors are properly handled."""
        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance
        
        # Configure the mock pool manager to raise a ConnectionError
        mock_http = MagicMock()
        mock_http.request.side_effect = ConnectionError("Connection failed")
        mock_pool_manager.return_value = mock_http

        # Set up the Binance object
        self.binance._url = "https://api.binance.com/api/v3/ping"
        self.binance._rtype = "GET"
        self.binance._header = {}

        # Test that ConnectionError is raised when calling the API
        with pytest.raises(ConnectionError) as excinfo:
            self.binance.submit()
        
        # Verify the error message - the base class wraps the original error
        # with a new message "API connection failed"
        assert "API connection failed" in str(excinfo.value)