import json
import pytest
from unittest.mock import patch, MagicMock

from binance_api.binance.trading.spot_trading.market import SpotMarket
from binance_api.errors import APIError


class TestMarket:
    """Test suite for the Market class."""

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_orderbook_success(self, mock_timeout, mock_pool_manager):
        """Test the orderbook method successfully retrieves order book data from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_orderbook = {
            "lastUpdateId": 1027024,
            "bids": [["4.00000000", "431.00000000"]],
            "asks": [["4.00000200", "12.00000000"]]
        }
        mock_response.data.decode.return_value = json.dumps(sample_orderbook)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the orderbook method
        status, data = SpotMarket.orderbook("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_orderbook
        assert "bids" in data
        assert "asks" in data
        assert data["lastUpdateId"] == 1027024

        # Verify the mock was called correctly with the expected URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/depth?symbol=BTCUSDT" in call_args[1]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_trades_success(self, mock_timeout, mock_pool_manager):
        """Test the trades method successfully retrieves recent trades from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_trades = [
            {
                "id": 28457,
                "price": "4.00000100",
                "qty": "12.00000000",
                "quoteQty": "48.000012",
                "time": 1499865549590,
                "isBuyerMaker": True,
                "isBestMatch": True
            }
        ]
        mock_response.data.decode.return_value = json.dumps(sample_trades)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the trades method
        status, data = SpotMarket.trades("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_trades
        assert len(data) == 1
        assert data[0]["id"] == 28457
        assert data[0]["price"] == "4.00000100"

        # Verify the mock was called correctly with the expected URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/trades?symbol=BTCUSDT" in call_args[1]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_symbol_price_success(self, mock_timeout, mock_pool_manager):
        """Test the symbol_price method successfully retrieves price data from the Binance API."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_price = {"symbol": "BTCUSDT", "price": "23331.31000000"}
        mock_response.data.decode.return_value = json.dumps(sample_price)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the symbol_price method
        status, data = SpotMarket.symbol_price("BTCUSDT")

        # Verify the results
        assert status == 200
        assert data == sample_price
        assert data["symbol"] == "BTCUSDT"
        assert data["price"] == "23331.31000000"

        # Verify the mock was called correctly with the expected URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/ticker/price?symbol=BTCUSDT" in call_args[1]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_invalid_symbol_parameter(self, mock_timeout, mock_pool_manager):
        """Test that an invalid symbol parameter is handled correctly."""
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
            SpotMarket.orderbook("INVALID-SYMBOL")

        # Verify the error details
        assert excinfo.value.status == 400
        assert excinfo.value.message == "Invalid symbol"

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_optional_parameters_handling(self, mock_timeout, mock_pool_manager):
        """Test that optional parameters are correctly added to the URL."""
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

        # Call the klines method with optional parameters
        SpotMarket.klines("BTCUSDT", "1h", startTime=1499040000000, endTime=1499644799999, limit=500)

        # Verify the mock was called correctly with all parameters in the URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/klines?symbol=BTCUSDT&interval=1h" in call_args[1]
        assert "&startTime=1499040000000" in call_args[1]
        assert "&endTime=1499644799999" in call_args[1]
        assert "&limit=500" in call_args[1]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_multiple_symbols_parameter(self, mock_timeout, mock_pool_manager):
        """Test that the symbols parameter is correctly handled."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        sample_prices = [
            {"symbol": "BTCUSDT", "price": "23331.31000000"},
            {"symbol": "ETHUSDT", "price": "1800.12000000"}
        ]
        mock_response.data.decode.return_value = json.dumps(sample_prices)

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the symbol_price method with multiple symbols
        symbols = '["BTCUSDT","ETHUSDT"]'
        status, data = SpotMarket.symbol_price(symbols=symbols)

        # Verify the results
        assert status == 200
        assert data == sample_prices
        assert len(data) == 2
        assert data[0]["symbol"] == "BTCUSDT"
        assert data[1]["symbol"] == "ETHUSDT"
        
        # Verify the mock was called correctly with the expected URL
        mock_http.request.assert_called_once()
        call_args = mock_http.request.call_args[0]
        assert call_args[0] == "GET"
        assert "/ticker/price?symbols=" in call_args[1]
        assert "BTCUSDT" in call_args[1]
        assert "ETHUSDT" in call_args[1]