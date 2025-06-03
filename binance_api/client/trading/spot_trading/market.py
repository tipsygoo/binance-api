from typing import Optional

from binance_api.client.auth import Binance

class SpotMarket(Binance):
    """
    A class to interact with the Binance API for market data.

    This class provides various methods to retrieve market data such as order books, recent trades, historical trades,
    aggregate trades, candlestick data, average prices, and ticker information. It extends the Binance base class and
    uses class methods to perform HTTP GET requests to the Binance API endpoints.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    orderbook(symbol: str, limit: Optional[int] = None) -> tuple
        Get market's orderbook (depth).
    trades(symbol: str, limit: Optional[int] = None) -> tuple
        Get recent trades.
    historical_trades(symbol: str, limit: Optional[int] = None, fromId: Optional[int] = None) -> tuple
        Get older trades.
    agg_trades(symbol: str, fromId: Optional[int] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: Optional[int] = None) -> tuple
        Get compressed, aggregate trades.
    klines(symbol: str, interval: str, startTime: Optional[int] = None, endTime: Optional[int] = None, timeZone: Optional[int] = None, limit: Optional[int] = None) -> tuple
        Get kline/candlestick bars for a symbol.
    uiklines(symbol: str, interval: str, startTime: Optional[int] = None, endTime: Optional[int] = None, timeZone: Optional[int] = None, limit: Optional[int] = None) -> tuple
        Get modified kline data optimized for presentation of candlestick charts.
    avg_price(symbol: str) -> tuple
        Get current average price for a symbol.
    ticker24hr(symbol: Optional[str] = None, symbols: Optional[str] = None, responseType = None) -> tuple
        Retrieve all markets tickers for the last 24hr from exchange.
    trading_day(symbol: Optional[str] = None, symbols: Optional[str] = None, timeZone: Optional[int] = None, responseType: Optional[str] = None) -> tuple
        Get price change statistics for a trading day.
    symbol_price(symbol: Optional[str] = None, symbols: Optional[str] = None) -> tuple
        Get the latest price for a symbol or symbols.
    book_ticker(symbol: Optional[str] = None, symbols: Optional[str] = None) -> tuple
        Get the best price/qty on the order book for a symbol or symbols.
    ticker(symbol: Optional[str] = None, symbols: Optional[str] = None, windowSize: Optional[str] = None, responseType = None) -> tuple
        Get rolling window price change statistics.
    """
    @classmethod
    def orderbook(cls, symbol: str, limit: Optional[int] = None) -> tuple:
        """
        Get market's orderbook (depth).

        Parameters
        ----------
        symbol : str
            Market name
        limit : int
            Amount of orders to retrieve, Default 100; max 5000. If limit > 5000. then the response will truncate to 5000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.orderbook()
        (200, {"lastUpdateId": 1027024, "bids": [["4.00000000","431.00000000"]],"asks": [["4.00000200","12.00000000"]]})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/depth?symbol={symbol}'
        inst.url = inst.url if not limit else f'{inst.url}&limit={str(limit)}'
        inst.rtype = "GET"

        return inst.submit()
    
    @classmethod
    def trades(cls, symbol: str, limit: Optional[int] = None) -> tuple:
        """
        Get recent trades.

        Parameters
        ----------
        symbol : str
            The symbol for which to get recent trades.
        limit : int, optional
            The number of recent trades to retrieve. Default is 500; maximum is 1000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.trades("BTCUSDT")
        (200, [{"id": 28457, "price": "4.00000100", "qty": "12.00000000", "quoteQty": "48.000012", "time": 1499865549590, "isBuyerMaker": true, "isBestMatch": true}, ...])
        """
        inst = cls()
        inst.url = f'{inst._base_api}/trades?symbol={symbol}'
        inst.url = inst.url if not limit else f'{inst.url}&limit={str(limit)}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def historical_trades(cls, symbol: str, limit: Optional[int] = None, fromId: Optional[int] = None) -> tuple:
        """
        Get older trades.

        Parameters
        ----------
        symbol : str
            The symbol for which to get older trades.
        limit : int, optional
            The number of older trades to retrieve. Default is 500; maximum is 1000.
        fromId : int, optional
            Trade ID to fetch from. Default gets the most recent trades.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.historical_trades("BTCUSDT")
        (200, [{"id": 28457, "price": "4.00000100", "qty": "12.00000000", "quoteQty": "48.000012", "time": 1499865549590, "isBuyerMaker": true, "isBestMatch": true}, ...])
        """
        inst = cls()
        inst.url = f'{inst._base_api}/historicalTrades?symbol={symbol}'
        inst.url = inst.url if not limit else f'{inst.url}&limit={str(limit)}'
        inst.url = inst.url if not fromId else f'{inst.url}&fromId={str(fromId)}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def agg_trades(cls, symbol: str, fromId: Optional[int] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: Optional[int] = None) -> tuple:
        """
        Get compressed, aggregate trades. Trades that fill at the same time, from the same taker order, with the same price will have the quantity aggregated.

        If fromId, startTime, and endTime are not sent, the most recent aggregate trades will be returned.

        Parameters
        ----------
        symbol : str
            The symbol for which to get aggregate trades.
        fromId : int, optional
            ID to get aggregate trades from.
        startTime : int, optional
            Timestamp in ms to get aggregate trades from INCLUSIVE.
        endTime : int, optional
            Timestamp in ms to get aggregate trades until INCLUSIVE.
        limit : int, optional
            The number of aggregate trades to retrieve. Default is 500; maximum is 1000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.agg_trades("BTCUSDT")
        (200, [{"a": 26129, "p": "0.01633102", "q": "4.70443515", "f": 27781, "l": 27781, "T": 1498793709153, "m": true, "M": true}, ...])
        """
        inst = cls()
        inst.url = f'{inst._base_api}/aggTrades?symbol={symbol}'
        inst.url = inst.url if not fromId else f'{inst.url}&fromId={str(fromId)}'
        inst.url = inst.url if not startTime else f'{inst.url}&startTime={str(startTime)}'
        inst.url = inst.url if not endTime else f'{inst.url}&endTime={str(endTime)}'
        inst.url = inst.url if not limit else f'{inst.url}&limit={str(limit)}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def klines(cls, symbol: str, interval: str, startTime: Optional[int] = None, endTime: Optional[int] = None, timeZone: Optional[int] = None, limit: Optional[int] = None) -> tuple:
        """
        Retrieve kline/candlestick bars for a symbol. Klines are uniquely identified by their open time.

        Parameters
        ----------
        symbol : str
            The symbol for which to get kline/candlestick bars.
        interval : str
            The interval for the kline/candlestick bars.
        startTime : int, optional
            Timestamp in ms to get klines from INCLUSIVE.
        endTime : int, optional
            Timestamp in ms to get klines until INCLUSIVE.
        timeZone : str, optional
            Default: 0 (UTC). If provided, kline intervals are interpreted in that timezone instead of UTC.
        limit : int, optional
            The number of klines to retrieve. Default is 500; maximum is 1000.

        API Notes
        ---------
        If startTime and endTime are not sent, the most recent klines are returned.
        Supported values for timeZone:
        Hours and minutes (e.g. -1:00, 05:45)
        Only hours (e.g. 0, 8, 4)
        Accepted range is strictly [-12:00 to +14:00] inclusive.
        Note that startTime and endTime are always interpreted in UTC, regardless of timeZone.

        Supported kline intervals (case-sensitive):

        Interval	interval value
        seconds	1s
        minutes	1m, 3m, 5m, 15m, 30m
        hours	1h, 2h, 4h, 6h, 8h, 12h
        days	1d, 3d
        weeks	1w
        months	1M

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.klines("BTCUSDT", "1h")
        (200, [[1499040000000, "0.01634790", "0.80000000", "0.01575800", "0.01577100", "148976.11427815", 1499644799999, "2434.19055334", 308, "1756.87402397", "28.46694368", "0"], ...])
        """
        inst = cls()
        inst.url = f'{inst._base_api}/klines?symbol={symbol}&interval={interval}'
        inst.url = inst.url if not startTime else f'{inst.url}&startTime={str(startTime)}'
        inst.url = inst.url if not endTime else f'{inst.url}&endTime={str(endTime)}'
        inst.url = inst.url if not timeZone else f'{inst.url}&timeZone={str(timeZone)}'
        inst.url = inst.url if not limit else f'{inst.url}&limit={str(limit)}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def uiklines(cls, symbol: str, interval: str, startTime: Optional[int] = None, endTime: Optional[int] = None, timeZone: Optional[int] = None, limit: Optional[int] = None) -> tuple:
        """
        Retrieve modified kline data optimized for candlestick chart presentation.

        This method is similar to the `klines` method but returns data optimized for UI presentation.

        Parameters
        ----------
        symbol : str
            The symbol for which to get modified kline data.
        interval : str
            The interval for the kline/candlestick bars.
        startTime : int, optional
            Timestamp in ms to get klines from INCLUSIVE.
        endTime : int, optional
            Timestamp in ms to get klines until INCLUSIVE.
        timeZone : str, optional
            Default: 0 (UTC). If provided, kline intervals are interpreted in that timezone instead of UTC.
        limit : int, optional
            The number of klines to retrieve. Default is 500; maximum is 1000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.uiklines("BTCUSDT", "1h")
        (200, [[1499040000000, "0.01634790", "0.80000000", "0.01575800", "0.01577100", "148976.11427815", 1499644799999, "2434.19055334", 308, "1756.87402397", "28.46694368", "0"], ...])
        """
        inst = cls()
        inst.url = f'{inst._base_api}/uiKlines?symbol={symbol}&interval={interval}'
        inst.url = inst.url if not startTime else f'{inst.url}&startTime={str(startTime)}'
        inst.url = inst.url if not endTime else f'{inst.url}&endTime={str(endTime)}'
        inst.url = inst.url if not timeZone else f'{inst.url}&timeZone={str(timeZone)}'
        inst.url = inst.url if not limit else f'{inst.url}&limit={str(limit)}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def avg_price(cls, symbol: str) -> tuple:
        """
        Get the current average price for a symbol.

        Parameters
        ----------
        symbol : str
            The symbol for which to get the current average price.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.avg_price("BTCUSDT")
        (200, {"mins": 5, "price": "9.35751834", "closeTime": 1694061154503})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/avgPrice?symbol={symbol}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def ticker24hr(cls, symbol: Optional[str] = None, symbols: Optional[str] = None, responseType = None) -> tuple:
        """
        Retrieve all market tickers for the last 24 hours from the exchange.

        This method fetches the 24-hour ticker price change statistics for a specified symbol or symbols. If no symbol or symbols are provided, it returns the statistics for all symbols.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to get the 24-hour ticker price change statistics. Cannot be used in combination with the symbols parameter.
        symbols : str, optional
            A list of symbols for which to get the 24-hour ticker price change statistics. Examples of accepted format: ["BTCUSDT","BNBUSDT"] or %5B%22BTCUSDT%22,%22BNBUSDT%22%5D. Cannot be used in combination with the symbol parameter.
        responseType : str, optional
            The type of response to return. Supported values are FULL or MINI. If not provided, the default is FULL.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.ticker24hr("BTCUSDT")
        (200, {"symbol": "BTCUSDT", "priceChange": "500.00", "priceChangePercent": "5.00", ...})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/ticker/24hr'
        inst.url = inst.url if not (symbol and not symbols) else f'{inst.url}?symbol={symbol}'
        inst.url = inst.url if not (symbols and not symbol) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not all([symbol, symbols]) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not (responseType and any([symbol, symbols])) else f'{inst.url}&type={responseType}'
        inst.url = inst.url if not (responseType and not any([symbol, symbols])) else f'{inst.url}?type={responseType}'
        inst.rtype = "GET"

        return inst.submit()
    
    @classmethod
    def trading_day(cls, symbol: Optional[str] = None, symbols: Optional[str] = None, timeZone: Optional[int] = None, responseType: Optional[str] = None) -> tuple:
        """
        Get price change statistics for a trading day.

        This method retrieves the price change statistics for a trading day for a specified symbol or symbols. If no symbol or symbols are provided, it returns the statistics for all symbols.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to get the price change statistics. Cannot be used in combination with the symbols parameter.
        symbols : list, optional # TODO: check and validate this lists
            A list of symbols for which to get the price change statistics. Examples of accepted format: ["BTCUSDT","BNBUSDT"] or %5B%22BTCUSDT%22,%22BNBUSDT%22%5D. Cannot be used in combination with the symbol parameter.
        timeZone : int, optional
            The time zone for the statistics. Default is 0 (UTC). Supported values are in hours and minutes (e.g., -1:00, 05:45) or only hours (e.g., 0, 8, 4). Accepted range is strictly [-12:00 to +14:00] inclusive.
        responseType : str, optional
            The type of response to return. Supported values are FULL or MINI. If not provided, the default is FULL.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.trading_day("BTCUSDT")
        (200, {"symbol": "BTCUSDT", "priceChange": "500.00", "priceChangePercent": "5.00", ...})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/ticker/tradingDay'
        inst.url = inst.url if not (symbol and not symbols) else f'{inst.url}?symbol={symbol}'
        inst.url = inst.url if not (symbols and not symbol) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not all([symbol, symbols]) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not (timeZone and any([symbol, symbols])) else f'{inst.url}&timeZone={str(timeZone)}'
        inst.url = inst.url if not (timeZone and not any([symbol, symbols])) else f'{inst.url}?timeZone={str(timeZone)}'
        inst.url = inst.url if not (responseType and any([symbol, symbols, timeZone])) else f'{inst.url}&type={responseType}'
        inst.url = inst.url if not (responseType and not any([symbol, symbols, timeZone])) else f'{inst.url}?type={responseType}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def symbol_price(cls, symbol: Optional[str] = None, symbols: Optional[str] = None) -> tuple:
        """
        Get the latest price for a symbol or symbols.

        This method retrieves the most recent price for a specified symbol or a list of symbols. If neither parameter is provided, it returns the prices for all symbols.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to get the latest price. Cannot be used in combination with the symbols parameter.
        symbols : list, optional
            A list of symbols for which to get the latest prices. Examples of accepted format: ["BTCUSDT","BNBUSDT"] or %5B%22BTCUSDT%22,%22BNBUSDT%22%5D. Cannot be used in combination with the symbol parameter.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.symbol_price()
        (200, [{"symbol": "BTCUSDT","price": "23331.31000000"}, ...])
        >>> Market.symbol_price("LTCUSDT")
        (200, {"symbol": "LTCUSDT","price": "100.31000000"})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/ticker/price'
        inst.url = inst.url if not (symbol and not symbols) else f'{inst.url}?symbol={symbol}'
        inst.url = inst.url if not (symbols and not symbol) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not all([symbol, symbols]) else f'{inst.url}?symbols={symbols}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def book_ticker(cls, symbol: Optional[str] = None, symbols: Optional[str] = None) -> tuple:
        """
        Get the best price and quantity on the order book for a symbol or symbols.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to get the best price and quantity. Cannot be used in combination with the symbols parameter. If neither parameter is sent, prices for all symbols will be returned in an array.
        symbols : list, optional
            A list of symbols for which to get the best prices and quantities. Examples of accepted format: ["BTCUSDT","BNBUSDT"] or %5B%22BTCUSDT%22,%22BNBUSDT%22%5D. Cannot be used in combination with the symbol parameter.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.book_ticker()
        (200, {"symbol": "LTCBTC","bidPrice": "4.00000000","bidQty": "431.00000000","askPrice": "4.00000200","askQty": "9.00000000"})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/ticker/bookTicker'
        inst.url = inst.url if not (symbol and not symbols) else f'{inst.url}?symbol={symbol}'
        inst.url = inst.url if not (symbols and not symbol) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not all([symbol, symbols]) else f'{inst.url}?symbols={symbols}'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def ticker(cls, symbol: Optional[str] = None, symbols: Optional[str] = None, windowSize: Optional[str] = None, responseType = None) -> tuple:
        """
        Get rolling window price change statistics.

        This method retrieves the price change statistics over a rolling window for a specified symbol or a list of symbols. If neither parameter is provided, it returns the statistics for all symbols.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to get the rolling window price change statistics. Cannot be used in combination with the symbols parameter.
        symbols : list, optional
            A list of symbols for which to get the rolling window price change statistics. Examples of accepted format: ["BTCUSDT","BNBUSDT"] or %5B%22BTCUSDT%22,%22BNBUSDT%22%5D. Cannot be used in combination with the symbol parameter.
        windowSize : str, optional
            The size of the rolling window. Defaults to 1d if no parameter is provided. Supported values are:
                - Minutes: 1m, 2m, ..., 59m
                - Hours: 1h, 2h, ..., 23h
                - Days: 1d, ..., 7d
            Units cannot be combined (e.g., 1d2h is not allowed).
        responseType : str, optional
            The type of response to return. Supported values are FULL or MINI. If not provided, the default is FULL.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.

        Examples
        --------
        >>> Market.ticker("BTCUSDT")
        (200, {"symbol": "BTCUSDT", "priceChange": "500.00", "priceChangePercent": "5.00", ...})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/ticker'
        inst.url = inst.url if not (symbol and not symbols) else f'{inst.url}?symbol={symbol}'
        inst.url = inst.url if not (symbols and not symbol) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not all([symbol, symbols]) else f'{inst.url}?symbols={symbols}'
        inst.url = inst.url if not windowSize else f'{inst.url}&windowSize={windowSize}'
        inst.url = inst.url if not responseType else f'{inst.url}&type={responseType}'
        inst.rtype = "GET"
        
        return inst.submit()