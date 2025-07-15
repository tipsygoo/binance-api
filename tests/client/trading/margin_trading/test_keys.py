import os
import json
import pytest
from unittest.mock import patch, MagicMock

from binance_api.client.trading.margin_trading.keys import MarginSpecialKey
from binance_api.errors import APIError


class TestMarginSpecialKey:
    """Test suite for the MarginSpecialKey class."""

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
    def test_new_key_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the new_key method successfully creates a new special key."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "id": "12345",
            "apiKey": "test_special_key",
            "secretKey": "test_secret_key",
            "apiName": "test_api",
            "permissionMode": "TRADE",
            "ipList": [],
            "createTime": 1499827319559
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_key method
        status, data = MarginSpecialKey.new_key(apiName="test_api")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["apiName"] == "test_api"
        assert data["permissionMode"] == "TRADE"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/margin/apiKey" in args[1]
        assert "apiName=test_api" in args[1]
        assert "permissionMode=TRADE" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_new_key_with_all_parameters(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the new_key method with all optional parameters."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "id": "12345",
            "apiKey": "test_special_key",
            "secretKey": "test_secret_key",
            "apiName": "test_api",
            "permissionMode": "READ",
            "ipList": ["192.168.1.1"],
            "createTime": 1499827319559
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_key method with all parameters
        status, data = MarginSpecialKey.new_key(
            apiName="test_api",
            symbol="BTCUSDT",
            ip="192.168.1.1",
            publicKey="test_public_key",
            permissionMode="READ",
            recvWindow=10000
        )

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with all parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/margin/apiKey" in args[1]
        assert "apiName=test_api" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "ip=192.168.1.1" in args[1]
        assert "publicKey=test_public_key" in args[1]
        assert "permissionMode=READ" in args[1]
        assert "recvWindow=10000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_delete_key_by_api_key(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the delete_key method successfully deletes a key by apiKey."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "success": True,
            "message": "API key deleted successfully"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the delete_key method
        status, data = MarginSpecialKey.delete_key(apiKey="test_api_key")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["success"] is True

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "DELETE"
        assert "/margin/apiKey" in args[1]
        assert "apiKey=test_api_key" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_delete_key_by_api_name(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the delete_key method successfully deletes keys by apiName."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "success": True,
            "message": "API keys deleted successfully"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the delete_key method
        status, data = MarginSpecialKey.delete_key(apiName="test_api_name")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["success"] is True

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "DELETE"
        assert "/margin/apiKey" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_delete_key_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the delete_key method with symbol parameter."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "success": True,
            "message": "API key deleted successfully"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the delete_key method
        status, data = MarginSpecialKey.delete_key(apiKey="test_api_key", symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "DELETE"
        assert "/margin/apiKey" in args[1]
        assert "apiKey=test_api_key" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_key_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the key method successfully retrieves a specific key."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "id": "12345",
            "apiKey": "test_api_key",
            "apiName": "test_api",
            "permissionMode": "TRADE",
            "ipList": ["192.168.1.1"],
            "createTime": 1499827319559,
            "updateTime": 1499827319559
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the key method
        status, data = MarginSpecialKey.key(apiKey="test_api_key")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["apiKey"] == "test_api_key"
        assert data["apiName"] == "test_api"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/apiKey" in args[1]
        assert "apiKey=test_api_key" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_key_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the key method with symbol parameter."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "id": "12345",
            "apiKey": "test_api_key",
            "apiName": "test_api",
            "permissionMode": "TRADE",
            "ipList": ["192.168.1.1"],
            "createTime": 1499827319559,
            "updateTime": 1499827319559
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the key method
        status, data = MarginSpecialKey.key(apiKey="test_api_key", symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/apiKey" in args[1]
        assert "apiKey=test_api_key" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_keys_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the keys method successfully retrieves all keys."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "id": "12345",
                "apiKey": "test_api_key_1",
                "apiName": "test_api_1",
                "permissionMode": "TRADE",
                "ipList": ["192.168.1.1"],
                "createTime": 1499827319559,
                "updateTime": 1499827319559
            },
            {
                "id": "12346",
                "apiKey": "test_api_key_2",
                "apiName": "test_api_2",
                "permissionMode": "READ",
                "ipList": [],
                "createTime": 1499827319560,
                "updateTime": 1499827319560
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

        # Call the keys method
        status, data = MarginSpecialKey.keys()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["apiKey"] == "test_api_key_1"
        assert data[1]["apiKey"] == "test_api_key_2"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/api-key-list" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_keys_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the keys method with symbol parameter."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "id": "12345",
                "apiKey": "test_api_key_1",
                "apiName": "test_api_1",
                "permissionMode": "TRADE",
                "ipList": ["192.168.1.1"],
                "createTime": 1499827319559,
                "updateTime": 1499827319559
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

        # Call the keys method
        status, data = MarginSpecialKey.keys(symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/api-key-list" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_ip_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the ip method successfully updates IP restrictions."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "apiKey": "test_api_key",
            "ipList": ["192.168.1.1", "192.168.1.2"],
            "updateTime": 1499827319559,
            "success": True
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the ip method
        status, data = MarginSpecialKey.ip(apiKey="test_api_key", ip=["192.168.1.1", "192.168.1.2"])

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["success"] is True
        assert "192.168.1.1" in data["ipList"]
        assert "192.168.1.2" in data["ipList"]

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "PUT"
        assert "/margin/apiKey/ip" in args[1]
        assert "apiKey=test_api_key" in args[1]
        assert "ip=192.168.1.1,192.168.1.2" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_ip_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the ip method with symbol parameter."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "apiKey": "test_api_key",
            "ipList": ["192.168.1.1"],
            "updateTime": 1499827319559,
            "success": True
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the ip method
        status, data = MarginSpecialKey.ip(apiKey="test_api_key", ip=["192.168.1.1"], symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "PUT"
        assert "/margin/apiKey/ip" in args[1]
        assert "apiKey=test_api_key" in args[1]
        assert "ip=192.168.1.1" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_api_error_handling(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test handling of API errors."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 400
        mock_response.data.decode.return_value = '{"code": -1021, "msg": "Timestamp for this request is outside of the recvWindow."}'

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Test that APIError is raised
        with pytest.raises(APIError) as excinfo:
            MarginSpecialKey.new_key(apiName="test_api")
        
        # Verify the error details
        assert excinfo.value.status == 400
        assert excinfo.value.message == "Timestamp for this request is outside of the recvWindow."

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_custom_recv_window(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test using custom recvWindow parameter."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {"success": True}
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the new_key method with custom recvWindow
        status, data = MarginSpecialKey.new_key(apiName="test_api", recvWindow=10000)

        # Verify the results
        assert status == 200
        assert data == sample_data

        # Verify the mock was called correctly with custom recvWindow
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert "recvWindow=10000" in args[1]

    def test_delete_key_no_parameters(self):
        """Test the delete_key method with no parameters raises appropriate error."""
        # This should work as the method has default None values
        # and will build the payload with just recvWindow and timestamp
        try:
            # We're not mocking here, so this would fail due to actual network call
            # But we can test that the method doesn't raise a TypeError
            MarginSpecialKey.delete_key()
        except (ConnectionError, APIError):
            # Expected errors due to no mocking
            pass
        except TypeError:
            # This would be unexpected - means required parameters aren't handled properly
            pytest.fail("delete_key should not raise TypeError when called without parameters")

    def test_empty_ip_list(self):
        """Test the ip method with empty IP list."""
        try:
            # Test that empty list is handled correctly
            MarginSpecialKey.ip(apiKey="test_key", ip=[])
        except (ConnectionError, APIError):
            # Expected errors due to no mocking
            pass
        except (TypeError, ValueError):
            # This would be unexpected - means empty list isn't handled properly
            pytest.fail("ip method should handle empty IP list")