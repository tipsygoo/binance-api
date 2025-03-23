import os

import json
import hmac, hashlib
import urllib3, certifi

from binance_api.errors import APIError

from dotenv import load_dotenv
load_dotenv()


class Binance(object):
    """Sign and submit requests to Binance API.

    Parameters
    ----------
    object : _type_
        _description_

    Returns
    -------
    _type_
        _description_
    """
    BASE_ENDPOINT = os.getenv('BINANCE_API_ENDPOINT')
    API = os.getenv('BINANCE_API')
    SAPI = os.getenv('BINANCE_SAPI')

    connect_timeout = os.getenv('URL_CONNECT_TIMEOUT', 1)
    read_timeout = os.getenv('URL_READ_TIMEOUT', 4)

    HTTP = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs=certifi.where())
    TIMEOUT = urllib3.Timeout(connect=connect_timeout, read=read_timeout)

    def __init__(self):
        """
        Construct object instance.
        """
        self._url = ''
        self._method = ''
        self._payload = ''

        self.__header = {}
        self.__key = os.getenv('BINANCE_PUBLIC_KEY')
        self.__secret = os.getenv('BINANCE_SECRET_KEY')

    def __str__(self):
        """
        Custom string for an object.
        """
        customStr = f"""
            Method: {self._method}
            Url: {self._url}
            Payload: {self._payload}
        """

        return customStr

    def __repr__(self):
        """
        Printable representation of an object.
        """
        return f'Binance("{self._method}", "{self._url}", "{self._payload}")'

    @property
    def url(self):
        return self._url

    @property
    def method(self):
        return self._method

    @property
    def payload(self):
        return self._payload

    def _signature(self):
        """
        Sing url for protected API enpoints.
        """
        signature = hmac.new(self.__secret.encode('utf-8'), self._payload.encode('utf-8'), hashlib.sha256).hexdigest()

        self._url = self._url + '?' + self._payload + '&signature=' + signature
        self.__header = {'X-MBX-APIKEY' : self.__key}

    def _submit(self):
        """
        Submit request to API.

        Returns
        -------
        (int, object)

            >   429 | 418 response (IP limits)
                response.headers.decode('utf-8')['x-mbx-used-weight' | 'x-mbx-used-weight-1m']
        """
        try:
            response = Binance.HTTP.request(self._method, self._url, headers=self.__header, timeout=Binance.TIMEOUT)
            data = json.loads(response.data.decode('utf-8'))

            if response.status != 200:
                APIError(response.status, data['msg'])

            return (response.status, data)

        except ConnectionError as e:
            raise ConnectionError("Network connection failed") from e