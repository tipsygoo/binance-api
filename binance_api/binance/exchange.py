from binance_api.binance.auth import Binance

class Exchange(Binance):
    """
    A class to interact with the Binance API for various exchange-related endpoints.

    This class inherits from the Binance base class and provides class methods to
    interact with the Binance API. It includes methods to test connectivity, get
    server time, and retrieve exchange information.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    ping()
        Test connectivity to the Binance API.
    time()
        Get the server time from the Binance API.
    info()
        Retrieve the current exchange trading rules and symbol information.
    """
    @classmethod
    def ping(cls) -> tuple:
        """
        Test connectivity to the Binance API.

        This method sends a GET request to the /ping endpoint of the Binance API
        to check the connectivity status.

        Returns
        -------
        tuple
            The response from the Binance API indicating the connectivity status.

        Examples
        --------
        >>> Exchange.ping()
        (200, {})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/ping'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def time(cls) -> tuple:
        """
        Get the server time from the Binance API.

        This method sends a GET request to the /time endpoint of the Binance API
        to fetch the current server time.

        Returns
        -------
        tuple
            The response from the Binance API containing the server time.

        Examples
        --------
        >>> Exchange.time()
        (200, {"serverTime": 1565246363776})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/time'
        inst.rtype = "GET"

        return inst.submit()

    @classmethod
    def info(cls) -> tuple:
        """
        Retrieve the current exchange trading rules and symbol information.

        This method sends a GET request to the /exchangeInfo endpoint of the Binance API
        to fetch the current exchange trading rules and symbol information.

        Returns
        -------
        tuple
            The response from the Binance API containing exchange information.

        Examples
        --------
        >>> Exchange.info()
        (200, {"timezone": "UTC", "serverTime": 1565246363776, ...})
        """
        inst = cls()
        inst.url = f'{inst._base_api}/exchangeInfo'
        inst.rtype = "GET"
        
        return inst.submit()