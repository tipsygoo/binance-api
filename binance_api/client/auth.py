import os

import json
import logging # FIXME log to python loging or to customized log file?
import hmac, hashlib
import urllib3, certifi

from dotenv import load_dotenv

from binance_api.errors import APIError

load_dotenv()
logging.basicConfig(level=logging.INFO)


class Binance:
    """
    A class to interact with the Binance API.

    This class provides methods to construct and send HTTP requests to the Binance API,
    handle responses, and manage API keys and signatures for secure communication.

    Attributes
    ----------
    API : str
        The API endpoint for general Binance API requests, loaded from environment variables.
    SAPI : str
        The API endpoint for secure Binance API requests, loaded from environment variables.
    BASE_URL : str
        The base URL for the Binance API, loaded from environment variables.
    url : str
        The URL for the current request.
    rtype : str
        The request type (e.g., GET, POST) for the current request.
    payload : str
        The payload for the current request.
    _header : dict
        The headers for the current request.
    _base_api : str
        The base URL for the Binance API.
    _base_sapi : str
        The base URL for the secure Binance API.
    _key : str
        The public API key, loaded from environment variables.
    _secret : str
        The secret API key, loaded from environment variables.
    _conn_timeout: int
        The connect timeout for the HTTP request.
    _read_timeout: int
        The read timeout for the HTTP request.

    Methods
    -------
    __init__():
        Constructs a Binance object.
    __str__():
        Returns a custom string representation of the object.
    __repr__():
        Returns a printable representation of the object.
    signature():
        Signs the URL for protected API endpoints.
    submit():
        Submits an HTTP request to the Binance API and handles the response.
    """
    API = os.getenv("BINANCE_API")
    SAPI = os.getenv("BINANCE_SAPI")
    BASE_URL = os.getenv("BINANCE_API_BASE_URL")
    def __init__(self) -> None:
        """Constructs a Binance object"""
        self._url = ""
        self._rtype = ""
        self._payload = ""
        self._header = {}

        self._base_api = f'https://{Binance.BASE_URL}/{Binance.API}'
        self._base_sapi = f'https://{Binance.BASE_URL}/{Binance.SAPI}'

        self._key = os.getenv("BINANCE_PUBLIC_KEY", "")
        self._secret = os.getenv("BINANCE_SECRET_KEY", "")
        self._conn_timeout = os.getenv("URL_CONNECT_TIMEOUT", 1)
        self._read_timeout = os.getenv("URL_READ_TIMEOUT", 4)

    def __str__(self) -> str:
        """User-friendly output for a Binance object"""
        return f'''
            Request Type: {self._rtype}
            Url: {self._url}
            Payload: {self._payload}
        '''

    def __repr__(self) -> str:
        """Developer-friendly representation of a Binance object"""
        return f'Binance({repr(self._rtype)}, {repr(self._url)}, {repr(self._payload)})'

    @property
    def url(self) -> str:
        return self._url

    @url.setter
    def url(self, value: str) -> None:
        self._url = value

    @property
    def rtype(self) -> str:
        return self._rtype

    @rtype.setter
    def rtype(self, value: str) -> None:
        if value not in ["GET", "POST", "DELETE", "PUT"]:
            raise ValueError(f'{value} is not a valid request type')
        self._rtype = value

    @property
    def payload(self) -> str:
        return self._payload

    @payload.setter
    def payload(self, value: str) -> None:
        self._payload = value

    def signature(self) -> None:
        """
        Sign the URL for protected API endpoints.

        This method generates a HMAC SHA256 signature using the secret API key and the payload.
        It appends the signature to the URL and sets the appropriate headers for the request.

        Returns
        -------
        None
        """
        signature = hmac.new(self._secret.encode("utf-8"), self._payload.encode("utf-8"), hashlib.sha256).hexdigest()

        self._url = f'{self._url}?{self._payload}&signature={signature}'
        self._header = {"X-MBX-APIKEY" : self._key}

    def submit(self) -> tuple:
        """
        Submits an HTTP request to the Binance API.

        This method uses the request type, URL, and headers set in the object to make an HTTP request
        to the Binance API. It handles the response, checking for errors and returning the status and data.

        Returns
        -------
        tuple
            A tuple containing the response status and the data from the API.

        Raises
        ------
        ConnectionError
            If the API connection fails.

        Examples
        --------
        >>> binance = Binance()
        >>> binance.submit()
        (200, {"data": "example"})

        Error Codes
        -----------
        429 | 418 response (IP limits) response.headers.decode("utf-8")["x-mbx-used-weight" | "x-mbx-used-weight-1m"]
        451 (Eligibility)
        """
        http = urllib3.PoolManager(cert_reqs="CERT_REQUIRED", ca_certs=certifi.where())
        timeout = urllib3.Timeout(connect=int(self._conn_timeout), read=int(self._read_timeout))

        try:
            response = http.request(self._rtype, self._url, headers=self._header, timeout=timeout)
            data = json.loads(response.data.decode("utf-8"))

            if response.status != 200:
                logging.error(f'API Error: {response.status}, {data["msg"]}')
                raise APIError(response.status, data["msg"]) # FIXME this is not returning the error to be catched in the main script
                # return (response.status, data["msg"]) 

            return (response.status, data)
        
        except ConnectionError as e:
            logging.error("API connection failed", exc_info=True)
            raise ConnectionError("API connection failed") from e 
            # return (None, None) # FIXME loggin or raise error?