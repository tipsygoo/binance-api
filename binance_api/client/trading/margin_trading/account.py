from typing import Optional

from binance_api.client.auth import Binance
from binance_api.helpers import TimeStampMS


class MarginAccount(Binance):
    """
    Represents a margin trading account on the Binance platform.

    This class provides various methods to interact with the Binance API for margin trading purposes.
    It allows users to retrieve and manage margin account details, adjust leverage, enable or disable
    isolated margin accounts, and fetch capital flow data among other functionalities.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    personal_level_info(cls, recvWindow: int = 5000) -> tuple
        Retrieve personal margin level information.
    adjust_cross_margin_max_leverage(cls, maxLeverage: int, recvWindow: int = 5000) -> tuple
        Adjust the maximum leverage for cross margin trading.
    disable_isolated_margin_account(cls, symbol: str, recvWindow: int = 5000) -> tuple
        Disable an isolated margin account for a specific trading pair.
    enabled_isolated_margin_account(cls, symbol: str, recvWindow: int = 5000) -> tuple
        Enable an isolated margin account for a specific trading pair.
    cross_margin_account(cls, recvWindow: int = 5000) -> tuple
        Retrieve cross margin account details.
    cross_margin_data(cls, vipLevel: Optional[int] = None, coin: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve cross margin data.
    isolated_account_limit(cls, recvWindow: int = 5000) -> tuple
        Retrieve the limit of isolated margin accounts.
    isolated_margin_account(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve isolated margin account details.
    isolated_margin_data(cls, vipLevel: Optional[int] = None, coin: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve isolated margin data.
    capital_flow(cls, asset: Optional[str] = None, symbol: Optional[str] = None, transactionType: Optional[str] = None, limit: int = 500, recvWindow: int = 5000, **kwargs) -> tuple
        Retrieve capital flow data for margin trading.
    """
    @classmethod
    def personal_level_info(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve personal margin level information.

        This method fetches the personal margin level information from the Binance API. The margin level
        information includes details such as the current margin level, margin ratio, and other relevant
        metrics.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/tradeCoeff'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def adjust_cross_margin_max_leverage(cls, maxLeverage: int, recvWindow: int = 5000) -> tuple:
        """
        Adjust the maximum leverage for cross margin trading.

        This method allows the user to adjust the maximum leverage for cross margin trading on the Binance platform.
        The margin level must be higher than the initial risk ratio of the adjusted leverage. For example, the initial
        risk ratio of 3x leverage is 1.5, and for 5x leverage, it is 1.25.

        Parameters
        ----------
        maxLeverage : int
            The desired maximum leverage for cross margin trading.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/max-leverage'
        inst.rtype = "POST"

        inst.payload = f'maxLeverage={maxLeverage}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
        
    @classmethod
    def disable_isolated_margin_account(cls, symbol: str, recvWindow: int = 5000) -> tuple:
        """
        Disable an isolated margin account for a specific trading pair.

        This method diables an isolated margin account for a given trading pair on the Binance platform.
        Isolated margin accounts allow users to manage the margin for each trading pair separately.

        Parameters
        ----------
        symbol : str
            The trading pair symbol for which to disable the isolated margin account, e.g. "BTCUSDT".
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/isolated/account'
        inst.rtype = "DELETE"
        
        inst.payload = f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def enabled_isolated_margin_account(cls, symbol: str, recvWindow: int = 5000) -> tuple:
        """
        Enable an isolated margin account for a specific trading pair.

        This method enables an isolated margin account for a given trading pair on the Binance platform.
        Isolated margin accounts allow users to manage the margin for each trading pair separately.

        Parameters
        ----------
        symbol : str
            The trading pair symbol for which to enable the isolated margin account, e.g. "BTCUSDT".
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/isolated/account'
        inst.rtype = "POST"
        
        inst.payload = f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cross_margin_account(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve cross margin account details.

        This method fetches the details of the cross margin account from the Binance API. The cross margin
        account allows users to share their margin balance across multiple positions, reducing the risk of
        liquidation.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/account'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def cross_margin_data(cls, vipLevel: Optional[int] = None, coin: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve cross margin data.

        This method fetches the cross margin data from the Binance API. If the `vipLevel` is provided, it returns
        the specific margin data for that level. If the `coin` is provided, it returns the margin data for that coin.

        Parameters
        ----------
        vipLevel : int, optional
            User's current specific margin data will be returned if vipLevel is omitted, by default None.
        coin : str, optional
            The coin for which to retrieve margin data, e.g. "BTC". By default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/crossMarginData'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}'
        inst.payload = inst.payload if not vipLevel else f'&vipLevel={vipLevel}'
        inst.payload = inst.payload if not coin else f'{inst.payload}&coin={coin}'

        inst.payload = f'{inst.payload}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def isolated_account_limit(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the limit of isolated margin accounts.

        This method fetches the limit of isolated margin accounts from the Binance API. The limit includes
        details such as the maximum number of isolated margin accounts that can be created.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/isolated/accountLimit'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def isolated_margin_account(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve isolated margin account details.

        This method fetches the details of the isolated margin account for the specified trading pairs from the Binance API.
        Isolated margin accounts allow users to manage the margin for each trading pair separately.

        Parameters
        ----------
        symbol : Optional[str], optional
            Max 5 symbols can be sent; separated by ",". e.g. "BTCUSDT,BNBUSDT,ADAUSDT", by default None
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/isolated/account'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}' if not symbol else f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def isolated_margin_data(cls, vipLevel: Optional[int] = None, coin: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve isolated margin data.

        This method fetches the isolated margin data from the Binance API. If the `vipLevel` is provided, it returns
        the specific margin data for that level. If the `coin` is provided, it returns the margin data for that coin.

        Parameters
        ----------
        vipLevel : int, optional
            User's current specific margin data will be returned if vipLevel is omitted, by default None.
        coin : str, optional
            The coin for which to retrieve margin data, e.g. "BTC". By default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/crossMarginData'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}'
        inst.payload = inst.payload if not vipLevel else f'&vipLevel={vipLevel}'
        inst.payload = inst.payload if not coin else f'{inst.payload}&coin={coin}'

        inst.payload = f'{inst.payload}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def capital_flow(cls, asset: Optional[str] = None, symbol: Optional[str] = None, transactionType: Optional[str] = None, limit: int = 500, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Retrieve capital flow data for margin trading.

        This method fetches the capital flow data for margin trading from the Binance API. It supports querying
        data for the last 90 days and allows filtering by asset, symbol, and transaction type. Additional parameters
        such as startTime, endTime, and fromId can be provided for more specific queries.

        Parameters
        ----------
        asset : str, optional
            The asset for which to retrieve capital flow data, by default None.
        symbol : str, optional
            The trading pair symbol for which to retrieve capital flow data, by default None.
        transactionType : str, optional
            The type of transaction to filter the capital flow data, by default None.
        limit : int, optional
            The number of records to retrieve. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters for the query, such as 'startTime', 'endTime', and 'fromId'.

        API Notes
        ---------
        Supported types:
            TRANSFER("Transfer")
            BORROW("Borrow")
            REPAY("Repay")
            BUY_INCOME("Buy-Trading Income")
            BUY_EXPENSE("Buy-Trading Expense")
            SELL_INCOME("Sell-Trading Income")
            SELL_EXPENSE("Sell-Trading Expense")
            TRADING_COMMISSION("Trading Commission")
            BUY_LIQUIDATION("Buy by Liquidation")
            SELL_LIQUIDATION("Sell by Liquidation")
            REPAY_LIQUIDATION("Repay by Liquidation")
            OTHER_LIQUIDATION("Other Liquidation")
            LIQUIDATION_FEE("Liquidation Fee")
            SMALL_BALANCE_CONVERT("Small Balance Convert")
            COMMISSION_RETURN("Commission Return")
            SMALL_CONVERT("Small Convert")

        Additional parameters:
            startTime: The start time for the query, only supports querying data for the last 90 days.
            endTime: The end time for the query.
            fromId: If set, returns data with id > fromId. Otherwise, returns the latest data.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/capital-flow'
        inst.rtype = "GET"

        inst.payload = f'limit={limit}&recvWindow={recvWindow}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'
        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'
        inst.payload = inst.payload if not transactionType else f'{inst.payload}&type={transactionType}'

        inst.payload = inst.payload if not kwargs.get("startTime", False) else f'{inst.payload}&startTime={kwargs["startTime"]}'
        inst.payload = inst.payload if not kwargs.get("endTime", False) else f'{inst.payload}&endTime={kwargs["endTime"]}'
        inst.payload = inst.payload if not kwargs.get("fromId", False) else f'{inst.payload}&fromId={kwargs["fromId"]}'
        
        inst.payload = f'{inst.payload}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()