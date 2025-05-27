from typing import Optional

from binance_api.client.auth import Binance
from binance_api.helpers import TimeStampMS


class MarginMarket(Binance):
    """
    A class to interact with Binance's margin trading market endpoints.

    This class provides methods to retrieve various margin trading data from the Binance API,
    such as cross margin collateral ratios, margin pairs, isolated margin symbols, margin assets,
    delist schedules, isolated margin tier data, price indices, available inventory, and leverage brackets.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    cross_margin_collateral_ratio(cls, recvWindow: int = 5000) -> tuple
        Retrieve the cross margin collateral ratio from the Binance API.
    cross_margin_pairs(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve cross margin pairs from the Binance API.
    isolated_margin_symbols(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve isolated margin symbols from the Binance API.
    margin_assets(cls, asset: Optional[str] = None, recvWindow: int = 5000) -> tuple
        Retrieve margin assets from the Binance API.
    delist_schedule(cls, recvWindow: int = 5000) -> tuple
        Retrieve the assets that will be delisted from the Binance API.
    isolated_margin_tier_data(cls, symbol: str, tier: Optional[int] = None, recvWindow: int = 5000) -> tuple
        Retrieve isolated margin tier data from the Binance API.
    price_index(cls, symbol: str, recvWindow: int = 5000) -> tuple
        Retrieve the price index for a given symbol from the Binance API.
    available_inventory(cls, marginMode: str, recvWindow: int = 5000) -> tuple
        Retrieve available inventory for margin or isolated margin from the Binance API.
    leverage_bracket(cls, recvWindow: int = 5000) -> tuple
        Retrieve leverage bracket information from the Binance API.
    """
    @classmethod
    def cross_margin_collateral_ratio(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the cross margin collateral ratio from the Binance API.

        This method sends a GET request to the Binance API to fetch the cross margin collateral ratio.
        The collateral ratio is a measure used in margin trading to determine the amount of collateral
        required to maintain a margin position.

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
        inst.url = f'{inst._base_sapi}/margin/crossMarginCollateralRatio'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def cross_margin_pairs(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve cross margin pairs from the Binance API.

        This method sends a GET request to the Binance API to fetch information about cross margin pairs.
        If a symbol is provided, it fetches information specific to that symbol; otherwise, it fetches
        information for all cross margin pairs.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to get recent trades. Default is None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/allPairs'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}' if not symbol else f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def isolated_margin_symbols(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve isolated margin symbols from the Binance API.

        This method sends a GET request to the Binance API to fetch information about isolated margin symbols.
        If a symbol is provided, it fetches information specific to that symbol; otherwise, it fetches
        information for all isolated margin symbols.

        Parameters
        ----------
        symbol : str, optional
            The symbol for which to get recent trades. Default is None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/isolated/allPairs'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}' if not symbol else f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def margin_assets(cls, asset: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve margin assets from the Binance API.

        This method sends a GET request to the Binance API to fetch information about margin assets.
        If an asset is provided, it fetches information specific to that asset; otherwise, it fetches
        information for all margin assets.

        Parameters
        ----------
        asset : str, optional
            The asset for which to get information. Default is None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/allAssets'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}' if not asset else f'asset={asset}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def delist_schedule(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the assets that will be delisted from the Binance API.

        This method sends a GET request to the Binance API to fetch information about assets that
        are going to be delisted from the platform.
        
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
        inst.url = f'{inst._base_sapi}/margin/delist-schedule'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def isolated_margin_tier_data(cls, symbol: str, tier: Optional[int] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve isolated margin tier data from the Binance API.

        This method sends a GET request to the Binance API to fetch information about isolated margin tier data.
        If a tier is provided, it fetches information specific to that tier; otherwise, it fetches
        information for all tiers associated with the given symbol.

        Parameters
        ----------
        symbol : str
            The symbol for which to get isolated margin tier data.
        tier : Optional[int], optional
            The tier level for which to get information. Default is None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/isolatedMarginTier'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}'
        inst.payload = inst.payload if not tier else f'{inst.payload}&tier={tier}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def price_index(cls, symbol: str, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the price index for a given symbol from the Binance API.

        This method sends a GET request to the Binance API to fetch the price index for a specified symbol.
        The price index is used to track the price of an asset over time.

        Parameters
        ----------
        symbol : str
            The symbol for which to get the price index.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/priceIndex'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def available_inventory(cls, marginMode: str, recvWindow: int = 5000) -> tuple:
        """
        Retrieve available inventory for margin or isolated margin from the Binance API.

        This method sends a GET request to the Binance API to fetch information about available inventory.
        The margin mode can be either MARGIN or ISOLATED.

        Parameters
        ----------
        marginMode : str
            The type of the account to query from, either 'MARGIN' or 'ISOLATED'.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the HTTP status code and the JSON response from the Binance API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/available-inventory'
        inst.rtype = "GET"

        inst.payload = f'type={marginMode}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def leverage_bracket(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve leverage bracket information from the Binance API.

        This method sends a GET request to the Binance API to fetch information about leverage brackets.
        Leverage brackets provide details on the maximum leverage and associated margin requirements
        for different asset tiers.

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
        inst.url = f'{inst._base_sapi}/margin/leverageBracket'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()