import os
import json

from unittest.mock import patch, MagicMock

from binance_api.client.trading.margin_trading.account import MarginAccount


class TestMarginAccount:
    """Test suite for the MarginAccount class."""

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
    def test_personal_level_info_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the personal_level_info method successfully retrieves margin level information from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "marginLevel": 2.0,
            "totalAssetOfBtc": "0.09",
            "totalLiabilityOfBtc": "0.045",
            "totalNetAssetOfBtc": "0.045",
            "tradeEnabled": True
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the personal_level_info method
        status, data = MarginAccount.personal_level_info()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["marginLevel"] == 2.0
        assert data["totalAssetOfBtc"] == "0.09"
        assert data["tradeEnabled"] is True

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/tradeCoeff" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_adjust_cross_margin_max_leverage_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the adjust_cross_margin_max_leverage method successfully adjusts leverage from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "maxLeverage": 3,
            "initialRiskRatio": 1.5,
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

        # Call the adjust_cross_margin_max_leverage method
        status, data = MarginAccount.adjust_cross_margin_max_leverage(maxLeverage=3)

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["maxLeverage"] == 3
        assert data["initialRiskRatio"] == 1.5
        assert data["success"] is True

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "/margin/max-leverage" in args[1]
        assert "maxLeverage=3" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_enable_disable_isolated_margin_account(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the enable and disable isolated margin account methods successfully work with the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response for enable
        mock_response_enable = MagicMock()
        mock_response_enable.status = 200
        sample_data_enable = {
            "symbol": "BTCUSDT",
            "enabled": True
        }
        mock_response_enable.data.decode.return_value = json.dumps(sample_data_enable)

        # Set up mock response for disable
        mock_response_disable = MagicMock()
        mock_response_disable.status = 200
        sample_data_disable = {
            "symbol": "BTCUSDT",
            "enabled": False
        }
        mock_response_disable.data.decode.return_value = json.dumps(sample_data_disable)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager for enable
        mock_http = MagicMock()
        mock_http.request.side_effect = [mock_response_enable, mock_response_disable]
        mock_pool_manager.return_value = mock_http

        # Call the enabled_isolated_margin_account method
        status_enable, data_enable = MarginAccount.enabled_isolated_margin_account(symbol="BTCUSDT")

        # Verify the enable results
        assert status_enable == 200
        assert data_enable == sample_data_enable
        assert data_enable["symbol"] == "BTCUSDT"
        assert data_enable["enabled"] is True

        # Verify the mock was called correctly for enable
        assert mock_http.request.call_count == 1
        args_enable, kwargs_enable = mock_http.request.call_args_list[0]
        assert args_enable[0] == "POST"
        assert "/margin/isolated/account" in args_enable[1]
        assert "symbol=BTCUSDT" in args_enable[1]
        assert "recvWindow=5000" in args_enable[1]
        assert "timestamp=1499827319559" in args_enable[1]
        assert "signature=" in args_enable[1]
        assert "X-MBX-APIKEY" in kwargs_enable["headers"]

        # Call the disable_isolated_margin_account method
        status_disable, data_disable = MarginAccount.disable_isolated_margin_account(symbol="BTCUSDT")

        # Verify the disable results
        assert status_disable == 200
        assert data_disable == sample_data_disable
        assert data_disable["symbol"] == "BTCUSDT"
        assert data_disable["enabled"] is False

        # Verify the mock was called correctly for disable
        assert mock_http.request.call_count == 2
        args_disable, kwargs_disable = mock_http.request.call_args_list[1]
        assert args_disable[0] == "DELETE"
        assert "/margin/isolated/account" in args_disable[1]
        assert "symbol=BTCUSDT" in args_disable[1]
        assert "recvWindow=5000" in args_disable[1]
        assert "timestamp=1499827319559" in args_disable[1]
        assert "signature=" in args_disable[1]
        assert "X-MBX-APIKEY" in kwargs_disable["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_cross_margin_account_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the cross_margin_account method successfully retrieves account details from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "borrowEnabled": True,
            "marginLevel": "11.64405625",
            "totalAssetOfBtc": "6.82728457",
            "totalLiabilityOfBtc": "0.58633215",
            "totalNetAssetOfBtc": "6.24095242",
            "tradeEnabled": True,
            "transferEnabled": True,
            "userAssets": [
                {
                    "asset": "BTC",
                    "borrowed": "0.00000000",
                    "free": "0.00000000",
                    "interest": "0.00000000",
                    "locked": "0.00000000",
                    "netAsset": "0.00000000"
                },
                {
                    "asset": "ETH",
                    "borrowed": "0.00000000",
                    "free": "0.00000000",
                    "interest": "0.00000000",
                    "locked": "0.00000000",
                    "netAsset": "0.00000000"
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

        # Call the cross_margin_account method
        status, data = MarginAccount.cross_margin_account()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["borrowEnabled"] is True
        assert data["marginLevel"] == "11.64405625"
        assert len(data["userAssets"]) == 2
        assert data["userAssets"][0]["asset"] == "BTC"
        assert data["userAssets"][1]["asset"] == "ETH"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/account" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_isolated_margin_account_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the isolated_margin_account method with symbol parameter successfully retrieves account details from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "assets": [
                {
                    "baseAsset": {
                        "asset": "BTC",
                        "borrowEnabled": True,
                        "borrowed": "0.00000000",
                        "free": "0.00000000",
                        "interest": "0.00000000",
                        "locked": "0.00000000",
                        "netAsset": "0.00000000",
                        "netAssetOfBtc": "0.00000000",
                        "repayEnabled": True,
                        "totalAsset": "0.00000000"
                    },
                    "quoteAsset": {
                        "asset": "USDT",
                        "borrowEnabled": True,
                        "borrowed": "0.00000000",
                        "free": "0.00000000",
                        "interest": "0.00000000",
                        "locked": "0.00000000",
                        "netAsset": "0.00000000",
                        "netAssetOfBtc": "0.00000000",
                        "repayEnabled": True,
                        "totalAsset": "0.00000000"
                    },
                    "isolatedCreated": True,
                    "marginLevel": "0.00000000",
                    "marginLevelStatus": "EXCESSIVE",
                    "marginRatio": "0.00000000",
                    "indexPrice": "10000.00000000",
                    "liquidatePrice": "1000.00000000",
                    "liquidateRate": "1.00000000",
                    "tradeEnabled": True,
                    "enabled": True,
                    "symbol": "BTCUSDT"
                }
            ],
            "totalAssetOfBtc": "0.00000000",
            "totalLiabilityOfBtc": "0.00000000",
            "totalNetAssetOfBtc": "0.00000000"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the isolated_margin_account method with symbol
        status, data = MarginAccount.isolated_margin_account(symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data["assets"]) == 1
        assert data["assets"][0]["symbol"] == "BTCUSDT"
        assert data["assets"][0]["baseAsset"]["asset"] == "BTC"
        assert data["assets"][0]["quoteAsset"]["asset"] == "USDT"
        assert data["assets"][0]["enabled"] is True

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/isolated/account" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_capital_flow_with_filters(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the capital_flow method with filters successfully retrieves data from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "asset": "BTC",
                "symbol": "BTCUSDT",
                "type": "BORROW",
                "amount": "0.00001000",
                "timestamp": 1566898385920,
                "tranId": 123456
            },
            {
                "asset": "BTC",
                "symbol": "BTCUSDT",
                "type": "REPAY",
                "amount": "0.00001000",
                "timestamp": 1566898385920,
                "tranId": 123457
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

        # Call the capital_flow method with filters
        status, data = MarginAccount.capital_flow(
            asset="BTC",
            symbol="BTCUSDT",
            transactionType="BORROW",
            limit=10,
            startTime=1566800000000,
            endTime=1566900000000
        )

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["asset"] == "BTC"
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["type"] == "BORROW"
        assert data[1]["type"] == "REPAY"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/capital-flow" in args[1]
        assert "asset=BTC" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "type=BORROW" in args[1]
        assert "limit=10" in args[1]
        assert "startTime=1566800000000" in args[1]
        assert "endTime=1566900000000" in args[1]
        assert "recvWindow=5000" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]