from typing import Optional, List
from binance_api.client.auth import Binance
from binance_api.helpers import TimeStampMS


class MarginSpecialKey(Binance):
    """
    A class to manage special keys for low-latency margin trading on Binance.

    This class provides methods to create, delete, retrieve, and edit special keys used for low-latency margin trading.
    It inherits from the Binance base class and utilizes its authentication and request handling mechanisms.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    new_key(apiName: str, symbol: str = None, ip: str = None, publicKey: str = None, permissionMode: str= "TRADE", recvWindow: int = 5000) -> tuple:
        Create a new special key for low-latency margin trading.
    delete_key(apiKey: str = None, apiName: str = None, symbol: str = None, recvWindow: int = 5000) -> tuple:
        Delete a special key for low-latency margin trading.
    key(apiKey: str, symbol: str = None, recvWindow: int = 5000) -> tuple:
        Retrieve details of a specific special key for low-latency margin trading.
    keys(symbol: str = None, recvWindow: int = 5000) -> tuple:
        Retrieve a list of special keys for low-latency margin trading.
    ip(apiKey: str, ip: list, symbol: str = None, recvWindow: int = 5000) -> tuple:
        Edit IP restriction for a special key used in low-latency margin trading.
    """

    @classmethod
    def new_key(cls, apiName: str, symbol: Optional[str] = None, ip: Optional[str] = None, publicKey: Optional[str] = None, permissionMode: str= "TRADE", recvWindow: int = 5000) -> tuple:
        """
        Create a new special key for low-latency margin trading.

        Binance Margin offers low-latency trading through a special key, available exclusively to users with VIP level 4 or higher.
        Supported API keys: Ed25519 (recommended), HMAC, RSA.

        Parameters
        ----------
        apiName : str
            The name of the API.
        symbol : str, optional
            The isolated margin pair, by default None.
        ip : str, optional
            Can be added in batches, separated by commas. Max 30 for an API key, by default None.
        publicKey : str, optional
            If provided, it will create an RSA or Ed25519 key. Needs to be URL-encoded.
        permissionMode : str, optional
            Only for the Ed25519 API key, and does not affect other encryption methods. Either "TRADE" or "READ", by default "TRADE".
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/apiKey'
        inst.rtype = "POST"

        inst.payload = f'apiName={apiName}&permissionMode={permissionMode}'

        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'
        inst.payload = inst.payload if not ip else f'{inst.payload}&ip={ip}'
        inst.payload = inst.payload if not publicKey else f'{inst.payload}&publicKey={publicKey}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def delete_key(cls, apiKey: Optional[str] = None, apiName: Optional[str] = None, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Delete a special key for low-latency margin trading.

        This method deletes a special key used for low-latency margin trading.
        If `apiKey` is provided, `apiName` will be ignored. If `apiName` is provided without `apiKey`, all API keys associated with the given `apiName` will be deleted.

        Parameters
        ----------
        apiKey : str, optional
            The API key to be deleted, by default None.
        apiName : str, optional
            The name of the API whose keys are to be deleted, by default None.
        symbol : str, optional
            The isolated margin pair, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/apiKey'
        inst.rtype = "DELETE"

        inst.payload = f'recvWindow={recvWindow}'

        inst.payload = inst.payload if not apiKey else f'{inst.payload}&apiKey={apiKey}'
        inst.payload = inst.payload if not apiName else f'{inst.payload}&apiName={apiName}'
        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def key(cls, apiKey: str, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve details of a specific special key for low-latency margin trading.

        This method fetches the details of a special key used for low-latency margin trading based on the provided API key.

        Parameters
        ----------
        apiKey : str
            The API key whose details are to be retrieved.
        symbol : str, optional
            The isolated margin pair, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/apiKey'
        inst.rtype = "GET"

        inst.payload = f'apiKey={apiKey}'

        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def keys(cls, symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve a list of special keys for low-latency margin trading.

        This method fetches a list of special keys used for low-latency margin trading. If a symbol is provided, the list will be filtered by the specified isolated margin pair.

        Parameters
        ----------
        symbol : str, optional
            The isolated margin pair, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/api-key-list'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}'

        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def ip(cls, apiKey: str, ip: List[str], symbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Edit IP restriction for a special key used in low-latency margin trading.

        This method modifies the IP restriction settings for a special key used in low-latency margin trading. This only applies to Special Key for Low Latency Trading.

        Parameters
        ----------
        apiKey : str
            The API key for which the IP restriction is to be edited.
        ip : list
            A list of IP addresses to be added in batches, separated by commas. Max 30 for an API key.
        symbol : str, optional
            The isolated margin pair, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/margin/apiKey/ip'
        inst.rtype = "PUT"

        inst.payload = f'apiKey={apiKey}&ip={",".join(ip)}'

        inst.payload = inst.payload if not symbol else f'{inst.payload}&symbol={symbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()