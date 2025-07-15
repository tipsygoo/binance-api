import os
import json
import pytest
from unittest.mock import patch, MagicMock

from binance_api.client.trading.margin_trading.market import MarginMarket
from binance_api.errors import APIError


class TestMarginMarket:
    """Test suite for the MarginMarket class."""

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
    def test_cross_margin_pairs_without_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the cross_margin_pairs method successfully retrieves all cross margin pairs from the Binance API."""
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

        # Call the cross_margin_pairs method without symbol
        status, data = MarginMarket.cross_margin_pairs()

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
    def test_cross_margin_pairs_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the cross_margin_pairs method successfully retrieves specific cross margin pair from the Binance API."""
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

        # Call the cross_margin_pairs method with symbol
        status, data = MarginMarket.cross_margin_pairs(symbol="BTCUSDT")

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
            MarginMarket.cross_margin_pairs(symbol="INVALID-SYMBOL")

        # Verify the error details
        assert excinfo.value.status == 400
        assert excinfo.value.message == "Invalid symbol"
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_isolated_margin_symbols_without_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the isolated_margin_symbols method successfully retrieves all isolated margin symbols from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "symbol": "BTCUSDT",
                "base": "BTC",
                "quote": "USDT",
                "isMarginTrade": True,
                "isBuyAllowed": True,
                "isSellAllowed": True
            },
            {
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

        # Call the isolated_margin_symbols method without symbol
        status, data = MarginMarket.isolated_margin_symbols()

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
        assert "/margin/isolated/allPairs" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_isolated_margin_symbols_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the isolated_margin_symbols method successfully retrieves specific isolated margin symbol from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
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

        # Call the isolated_margin_symbols method with symbol
        status, data = MarginMarket.isolated_margin_symbols(symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["symbol"] == "BTCUSDT"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/isolated/allPairs" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_margin_assets_without_asset(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the margin_assets method successfully retrieves all margin assets from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "assetName": "BTC",
                "assetFullName": "Bitcoin",
                "isBorrowable": True,
                "isMortgageable": True,
                "userMinBorrow": "0.0001",
                "userMinRepay": "0.0001"
            },
            {
                "assetName": "ETH",
                "assetFullName": "Ethereum",
                "isBorrowable": True,
                "isMortgageable": True,
                "userMinBorrow": "0.001",
                "userMinRepay": "0.001"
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

        # Call the margin_assets method without asset
        status, data = MarginMarket.margin_assets()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["assetName"] == "BTC"
        assert data[1]["assetName"] == "ETH"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/allAssets" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_margin_assets_with_asset(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the margin_assets method successfully retrieves specific margin asset from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "assetName": "BTC",
            "assetFullName": "Bitcoin",
            "isBorrowable": True,
            "isMortgageable": True,
            "userMinBorrow": "0.0001",
            "userMinRepay": "0.0001"
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the margin_assets method with asset
        status, data = MarginMarket.margin_assets(asset="BTC")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["assetName"] == "BTC"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/allAssets" in args[1]
        assert "asset=BTC" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_delist_schedule_success(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the delist_schedule method successfully retrieves delist schedule from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "coin": "DOGE",
                "delistTime": 1625097600000
            },
            {
                "coin": "XRP",
                "delistTime": 1625097600000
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

        # Call the delist_schedule method
        status, data = MarginMarket.delist_schedule()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["coin"] == "DOGE"
        assert data[1]["coin"] == "XRP"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/delist-schedule" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_isolated_margin_tier_data_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the isolated_margin_tier_data method successfully retrieves tier data for a symbol from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "symbol": "BTCUSDT",
                "tier": 1,
                "effectiveMultiple": "10",
                "initialRiskRatio": "1.5",
                "liquidationRiskRatio": "1.1",
                "baseAssetMaxBorrowable": "10",
                "quoteAssetMaxBorrowable": "100000"
            },
            {
                "symbol": "BTCUSDT",
                "tier": 2,
                "effectiveMultiple": "5",
                "initialRiskRatio": "2.0",
                "liquidationRiskRatio": "1.5",
                "baseAssetMaxBorrowable": "5",
                "quoteAssetMaxBorrowable": "50000"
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

        # Call the isolated_margin_tier_data method with symbol
        status, data = MarginMarket.isolated_margin_tier_data(symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[0]["tier"] == 1
        assert data[1]["tier"] == 2

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/isolatedMarginTier" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_price_index_with_symbol(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the price_index method successfully retrieves price index for a symbol from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = {
            "symbol": "BTCUSDT",
            "price": "45000.00",
            "calcTime": 1499827319559
        }
        mock_response.data.decode.return_value = json.dumps(sample_data)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the price_index method with symbol
        status, data = MarginMarket.price_index(symbol="BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert data["symbol"] == "BTCUSDT"
        assert data["price"] == "45000.00"

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/priceIndex" in args[1]
        assert "symbol=BTCUSDT" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_available_inventory_with_type(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the available_inventory method successfully retrieves inventory data from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "asset": "BTC",
                "inventory": "100.5"
            },
            {
                "asset": "ETH",
                "inventory": "1000.8"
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

        # Call the available_inventory method with type
        status, data = MarginMarket.available_inventory(marginMode="MARGIN")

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
        assert "/margin/available-inventory" in args[1]
        assert "type=MARGIN" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    @patch('binance_api.helpers.TimeStampMS.now')
    def test_leverage_bracket(self, mock_timestamp, mock_timeout, mock_pool_manager):
        """Test the leverage_bracket method successfully retrieves leverage bracket data from the Binance API."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1499827319559

        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_data = [
            {
                "symbol": "BTCUSDT",
                "brackets": [
                    {
                        "bracket": 1,
                        "initialLeverage": 20,
                        "notionalCap": 50000,
                        "notionalFloor": 0,
                        "maintMarginRatio": 0.025,
                        "cum": 0
                    },
                    {
                        "bracket": 2,
                        "initialLeverage": 10,
                        "notionalCap": 100000,
                        "notionalFloor": 50000,
                        "maintMarginRatio": 0.05,
                        "cum": 1250
                    }
                ]
            },
            {
                "symbol": "ETHUSDT",
                "brackets": [
                    {
                        "bracket": 1,
                        "initialLeverage": 20,
                        "notionalCap": 25000,
                        "notionalFloor": 0,
                        "maintMarginRatio": 0.025,
                        "cum": 0
                    }
                ]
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

        # Call the leverage_bracket method
        status, data = MarginMarket.leverage_bracket()

        # Verify the results
        assert status == 200
        assert data == sample_data
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert len(data[0]["brackets"]) == 2
        assert data[1]["symbol"] == "ETHUSDT"
        assert data[0]["brackets"][0]["initialLeverage"] == 20

        # Verify the mock was called correctly with the expected URL and parameters
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/margin/leverageBracket" in args[1]
        assert "timestamp=1499827319559" in args[1]
        assert "signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]