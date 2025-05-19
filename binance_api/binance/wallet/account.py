from typing import Optional

from binance_api.binance.auth import Binance
from binance_api.helpers import TimeStampMS

class Account(Binance):
    """
    Account class for interacting with Binance's account-related endpoints.

    This class provides various methods to retrieve and manage account information,
    such as account status, daily snapshots, and API key permissions. It also includes
    functionalities to enable or disable the fast withdraw switch.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods:
    --------
    info(cls, recvWindow: int = 5000) -> tuple
        Get current account information.
    status(cls, recvWindow: int = 5000) -> tuple
        Get account status detail.
    daily_snapshot(cls, snapshotType: str, startTime: int = None, endTime: int = None, limit: int = 7, recvWindow: int = 5000) -> tuple
        Get daily account snapshot.
    disable_fast_withdraw_switch(cls, recvWindow: int = 5000) -> tuple
        Disable fast withdraw switch for the account.
    enable_fast_withdraw_switch(cls, recvWindow: int = 5000) -> tuple
        Enable fast withdraw switch for the account.
    api_trading_status(cls, recvWindow: int = 5000) -> tuple
        Get account API trading status detail.
    api_key_permissions(cls, recvWindow: int = 5000) -> tuple
        Get API key permissions.
    system_status(cls) -> tuple
        Retrieve the current system status.
    """
    @classmethod
    def info(cls, recvWindow: int = 5000) -> tuple:
        """
        Get current account information.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/account/info'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def status(cls, recvWindow: int = 5000) -> tuple:
        """
        Get account status detail.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/account/status'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def daily_snapshot(cls, snapshotType: str, startTime: Optional[int] = None, endTime: Optional[int] = None, limit: int = 7, recvWindow: int = 5000) -> tuple:
        """
        Get daily account snapshot.

        Parameters
        ----------
        snapshotType : str
            The type of the snapshot to retrieve, eg. "SPOT", "MARGIN", "FUTURES"
        startTime : int, optional
            _description_, by default None
        endTime : int, optional
            _description_, by default None
        limit : int, optional
            The amount of days to retrieve, min 7 max 30 days. By default 7
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        The query time period must be less then 30 days
        Support query within the last one month only
        If startTimeand endTime not sent, return records of the last 7 days by default

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/accountSnapshot'
        inst.rtype = "GET"

        inst.payload = f'type={snapshotType}&limit={limit}'
        inst.payload = inst.payload if not startTime else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not endTime else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def disable_fast_withdraw_switch(cls, recvWindow: int = 5000) -> tuple:
        """
        This request will disable fastwithdraw switch under your account.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        You need to enable "trade" option for the api key which requests this endpoint.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/account/disableFastWithdrawSwitch'
        inst.rtype = "POST"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod    
    def enable_fast_withdraw_switch(cls, recvWindow: int = 5000) -> tuple:
        """
        This request will enable fastwithdraw switch under your account.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        You need to enable "trade" option for the api key which requests this endpoint.
        When Fast Withdraw Switch is on, transferring funds to a Binance account will be done instantly. There is no on-chain transaction, no transaction ID and no withdrawal fee.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/account/enableFastWithdrawSwitch'
        inst.rtype = "POST"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def api_trading_status(cls, recvWindow: int = 5000) -> tuple:
        """
        Get account api trading status detail.

        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/account/apiTradingStatus'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod    
    def api_key_permissions(cls, recvWindow: int = 5000) -> tuple:
        """
        Get API Key Permission.
        
        Parameters
        ----------
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
            
        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/account/apiRestrictions'
        inst.rtype = "GET"
        
        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def system_status(cls) -> tuple:
        """
        Retrieve the current system status.
        
        This method sends a GET request to the /system/status SAPI endpoint of the
        Binance API to fetch the current system status.
        
        Returns
        -------
        tuple
            The response from the Binance API containing the system status.
        
        API Notes
        ---------
        status:
            0: normal, 1: system maintenance
        msg:
            "normal", "system_maintenance"
        
        Examples
        --------
        >>> Exchange.status()
        (200, {"status": 0, "msg": "normal"})
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/system/status'
        inst.rtype = "GET"
        
        return inst.submit()