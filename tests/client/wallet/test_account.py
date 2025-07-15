import os
import json
from unittest.mock import patch, MagicMock

from binance_api.client.wallet.account import Account

class TestAccount:
    """Test suite for the Account class in the wallet module."""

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
    def test_info_success(self, mock_timeout, mock_pool_manager):
        """Test the info method successfully retrieves account information from the Binance API."""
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

        # Call the info method
        status, data = Account.info()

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
        assert "/account/info" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_status_success(self, mock_timeout, mock_pool_manager):
        """Test the status method successfully retrieves account status from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_status = {
            "data": "Normal",
            "status": 0
        }
        mock_response.data.decode.return_value = json.dumps(sample_status)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the status method
        status, data = Account.status()

        # Verify the results
        assert status == 200
        assert data == sample_status
        assert data["data"] == "Normal"
        assert data["status"] == 0

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/account/status" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_daily_snapshot_success(self, mock_timeout, mock_pool_manager):
        """Test the daily_snapshot method successfully retrieves daily account snapshot from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_snapshot = {
            "code": 200,
            "msg": "success",
            "snapshotVos": [
                {
                    "data": {
                        "balances": [
                            {
                                "asset": "BTC",
                                "free": "0.09905021",
                                "locked": "0.00000000"
                            },
                            {
                                "asset": "USDT",
                                "free": "1.89109409",
                                "locked": "0.00000000"
                            }
                        ],
                        "totalAssetOfBtc": "0.09942700"
                    },
                    "type": "SPOT",
                    "updateTime": 1576281599000
                }
            ]
        }
        mock_response.data.decode.return_value = json.dumps(sample_snapshot)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the daily_snapshot method
        status, data = Account.daily_snapshot("SPOT")

        # Verify the results
        assert status == 200
        assert data == sample_snapshot
        assert data["code"] == 200
        assert data["msg"] == "success"
        assert len(data["snapshotVos"]) == 1
        assert data["snapshotVos"][0]["type"] == "SPOT"
        assert len(data["snapshotVos"][0]["data"]["balances"]) == 2

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/accountSnapshot" in args[1]
        assert "type=SPOT" in args[1]
        assert "limit=7" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_disable_fast_withdraw_switch_success(self, mock_timeout, mock_pool_manager):
        """Test the disable_fast_withdraw_switch method successfully disables fast withdraw switch."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_response = {
            "msg": "success"
        }
        mock_response.data.decode.return_value = json.dumps(sample_response)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the disable_fast_withdraw_switch method
        status, data = Account.disable_fast_withdraw_switch()

        # Verify the results
        assert status == 200
        assert data == sample_response
        assert data["msg"] == "success"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/account/disableFastWithdrawSwitch" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_enable_fast_withdraw_switch_success(self, mock_timeout, mock_pool_manager):
        """Test the enable_fast_withdraw_switch method successfully enables fast withdraw switch."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_response = {
            "msg": "success"
        }
        mock_response.data.decode.return_value = json.dumps(sample_response)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the enable_fast_withdraw_switch method
        status, data = Account.enable_fast_withdraw_switch()

        # Verify the results
        assert status == 200
        assert data == sample_response
        assert data["msg"] == "success"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/account/enableFastWithdrawSwitch" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_api_trading_status_success(self, mock_timeout, mock_pool_manager):
        """Test the api_trading_status method successfully retrieves API trading status."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_trading_status = {
            "data": {
                "isLocked": False,
                "plannedRecoverTime": 0,
                "triggerCondition": {
                    "GCR": 150,
                    "IFER": 150,
                    "UFR": 300
                },
                "updateTime": 1547630471725
            }
        }
        mock_response.data.decode.return_value = json.dumps(sample_trading_status)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the api_trading_status method
        status, data = Account.api_trading_status()

        # Verify the results
        assert status == 200
        assert data == sample_trading_status
        assert data["data"]["isLocked"] is False
        assert "triggerCondition" in data["data"]
        assert data["data"]["triggerCondition"]["GCR"] == 150

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/account/apiTradingStatus" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_api_key_permissions_success(self, mock_timeout, mock_pool_manager):
        """Test the api_key_permissions method successfully retrieves API key permissions."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_permissions = {
            "ipRestrict": False,
            "createTime": 1623840271000,
            "enableWithdrawals": False,
            "enableInternalTransfer": True,
            "permitsUniversalTransfer": True,
            "enableVanillaOptions": False,
            "enableReading": True,
            "enableFutures": False,
            "enableMargin": False,
            "enableSpotAndMarginTrading": False,
            "tradingAuthorityExpirationTime": 1628985600000
        }
        mock_response.data.decode.return_value = json.dumps(sample_permissions)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the api_key_permissions method
        status, data = Account.api_key_permissions()

        # Verify the results
        assert status == 200
        assert data == sample_permissions
        assert data["ipRestrict"] is False
        assert data["enableReading"] is True
        assert data["enableSpotAndMarginTrading"] is False

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/account/apiRestrictions" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
    
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_system_status_success(self, mock_timeout, mock_pool_manager):
        """Test the system_status method successfully retrieves the system status."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_response = {
            "status": 0,
            "msg": "normal"
        }
        mock_response.data.decode.return_value = json.dumps(sample_response)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the system_status method
        status, data = Account.system_status()

        # Verify the results
        assert status == 200
        assert data == sample_response
        assert data["status"] == 0
        assert data["msg"] == "normal"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/system/status" in args[1]