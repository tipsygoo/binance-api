import os
from unittest.mock import patch, MagicMock

from binance_api.client.wallet.asset import Asset


class TestAsset:
    """Test suite for the Asset class."""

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

    @patch('binance_api.helpers.TimeStampMS.now')
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_asset_details(self, mock_timeout, mock_pool_manager, mock_timestamp):
        """Test asset_details method."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1234567890123
        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''{
            "BTC": {
                "minWithdrawAmount": "0.00100000",
                "depositStatus": true,
                "withdrawFee": "0.00050000",
                "withdrawStatus": true,
                "depositTip": "Deposit to this address is disabled"
            },
            "ETH": {
                "minWithdrawAmount": "0.01000000",
                "depositStatus": true,
                "withdrawFee": "0.00500000",
                "withdrawStatus": true
            }
        }'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Asset.asset_details()

        # Verify the results
        assert status == 200
        assert "BTC" in data
        assert "ETH" in data
        assert data["BTC"]["minWithdrawAmount"] == "0.00100000"
        assert data["ETH"]["withdrawFee"] == "0.00500000"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/asset/assetDetail" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "&timestamp=1234567890123" in args[1]
        assert "&signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        assert kwargs["headers"]["X-MBX-APIKEY"] == "test_public_key"

    @patch('binance_api.helpers.TimeStampMS.now')
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_wallet_balance(self, mock_timeout, mock_pool_manager, mock_timestamp):
        """Test wallet_balance method."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1234567890123
        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''{
            "totalBalance": "0.00231659",
            "availableBalance": "0.00231659",
            "inOrderBalance": "0.00000000",
            "updateTime": 1677777777000,
            "accountType": "SPOT",
            "wallets": [
                {
                    "asset": "BTC",
                    "balance": "0.00231659",
                    "walletName": "Spot"
                }
            ]
        }'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Asset.wallet_balance(quoteAsset="BTC")

        # Verify the results
        assert status == 200
        assert data["totalBalance"] == "0.00231659"
        assert data["accountType"] == "SPOT"
        assert len(data["wallets"]) == 1
        assert data["wallets"][0]["asset"] == "BTC"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/asset/wallet/balance" in args[1]
        assert "quoteAsset=BTC" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "&timestamp=1234567890123" in args[1]
        assert "&signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('binance_api.helpers.TimeStampMS.now')
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_assets_with_default_parameters(self, mock_timeout, mock_pool_manager, mock_timestamp):
        """Test assets method with default parameters."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1234567890123
        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''[
            {
                "asset": "BTC",
                "free": "0.00231659",
                "locked": "0.00000000",
                "freeze": "0.00000000",
                "withdrawing": "0.00000000",
                "ipoable": "0.00000000",
                "btcValuation": "0.00231659"
            },
            {
                "asset": "ETH",
                "free": "0.05000000",
                "locked": "0.00000000",
                "freeze": "0.00000000",
                "withdrawing": "0.00000000",
                "ipoable": "0.00000000",
                "btcValuation": "0.00100000"
            }
        ]'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Asset.assets()

        # Verify the results
        assert status == 200
        assert isinstance(data, list)
        assert len(data) == 2
        assert data[0]["asset"] == "BTC"
        assert data[1]["asset"] == "ETH"
        assert data[0]["free"] == "0.00231659"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/asset/getUserAsset" in args[1]
        assert "needBtcValuation=false" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "&timestamp=1234567890123" in args[1]
        assert "&signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('binance_api.helpers.TimeStampMS.now')
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_assets_with_specific_asset(self, mock_timeout, mock_pool_manager, mock_timestamp):
        """Test assets method with specific asset."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1234567890123
        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''[
            {
                "asset": "BTC",
                "free": "0.00231659",
                "locked": "0.00000000",
                "freeze": "0.00000000",
                "withdrawing": "0.00000000",
                "ipoable": "0.00000000",
                "btcValuation": "0.00231659"
            }
        ]'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Asset.assets(asset="BTC", needBtcValuation=True)

        # Verify the results
        assert status == 200
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["asset"] == "BTC"
        assert data[0]["free"] == "0.00231659"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/asset/getUserAsset" in args[1]
        assert "needBtcValuation=true" in args[1]
        assert "asset=BTC" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "&timestamp=1234567890123" in args[1]
        assert "&signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('binance_api.helpers.TimeStampMS.now')
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_execute_universal_transfer(self, mock_timeout, mock_pool_manager, mock_timestamp):
        """Test execute_universal_transfer method."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1234567890123
        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''{
            "tranId": 13526853623
        }'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Asset.execute_universal_transfer(
            transferType="MAIN_UMFUTURE",
            asset="BTC",
            amount="0.01"
        )

        # Verify the results
        assert status == 200
        assert data["tranId"] == 13526853623

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/asset/transfer" in args[1]
        assert "type=MAIN_UMFUTURE" in args[1]
        assert "asset=BTC" in args[1]
        assert "amount=0.01" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "&timestamp=1234567890123" in args[1]
        assert "&signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('binance_api.helpers.TimeStampMS.now')
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_universal_transfer_history(self, mock_timeout, mock_pool_manager, mock_timestamp):
        """Test universal_transfer_history method."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1234567890123
        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''{
            "total": 1,
            "rows": [
                {
                    "asset": "BTC",
                    "amount": "0.01",
                    "type": "MAIN_UMFUTURE",
                    "status": "CONFIRMED",
                    "tranId": 13526853623,
                    "timestamp": 1677777777000
                }
            ]
        }'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Asset.universal_transfer_history(
            transferType="MAIN_UMFUTURE",
            startTime=1677000000000,
            endTime=1678000000000
        )

        # Verify the results
        assert status == 200
        assert data["total"] == 1
        assert len(data["rows"]) == 1
        assert data["rows"][0]["asset"] == "BTC"
        assert data["rows"][0]["type"] == "MAIN_UMFUTURE"
        assert data["rows"][0]["tranId"] == 13526853623

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "type=MAIN_UMFUTURE" in args[1]
        assert "startTime=1677000000000" in args[1]
        assert "endTime=1678000000000" in args[1]
        assert "current=1" in args[1]
        assert "size=10" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "&timestamp=1234567890123" in args[1]
        assert "&signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]