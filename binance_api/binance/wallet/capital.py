from typing import Optional

from binance_api.binance.auth import Binance
from binance_api.helpers import TimeStampMS


class Capital(Binance):
    """
    Capital class for interacting with Binance's capital-related endpoints.

    This class provides methods to interact with various capital-related endpoints of the Binance API,
    such as retrieving information about coins, submitting withdrawal requests, fetching withdrawal
    and deposit histories, and managing deposit addresses.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods:
    --------
    all_coins_info(recvWindow: int = 5000) -> tuple
        Get information of coins (available for deposit and withdraw) for user.
    withdraw(coin: str, amount: str, address: str, transactionFeeFlag: bool = False, walletType: int = 1, recvWindow: int = 5000, **kwargs) -> tuple
        Submit a withdraw request.
    withdraw_history(coin: str, status: int = 0, offset: int = 0, limit: int = 500, recvWindow: int = 5000, **kwargs) -> tuple
        Fetch withdraw history.
    withdraw_address_list(recvWindow: int = 5000) -> tuple
        Fetch withdraw address list.
    withdraw_quota() -> tuple
        Fetch withdraw quota.
    deposit_history(status: int = 0, offset: int = 0, limit: int = 500, recvWindow: int = 5000, **kwargs) -> tuple
        Fetch deposit history.
    deposit_address(coin: str, recvWindow: int = 5000, **kwargs) -> tuple
        Fetch deposit address with network.
    deposit_address_list(coin: str, network: str = None) -> tuple
        Fetch deposit address list with network.
    one_click_arrival_deposit_apply(depositId: str = None, txId: str = None, **kwargs) -> tuple
        Apply deposit credit for expired address (One click arrival).
    """
    @classmethod
    def all_coins_info(cls, recvWindow: int = 5000) -> tuple:
        """
        Get information of coins (available for deposit and withdraw) for user.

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
        inst.url = f'{inst._base_sapi}/capital/config/getall'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def withdraw(cls, coin: str, amount: str, address: str, transactionFeeFlag: bool = False, walletType: int = 1, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Submit a withdraw request.

        Parameters
        ----------
        coin : str
            The coin to withdraw.
        amount : str
            The amount to withdraw.
        address : str
            The address to withdraw to.
        transactionFeeFlag : bool, optional
            When making internal transfer, true for returning the fee to the destination account; false for returning the fee back to the departure account, by default False.
        walletType : int, optional
            The wallet type for withdraw, 0-spot wallet, 1-funding wallet. By default 1.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters, such as 'withdrawOrderId', 'addressTag', 'network', etc.

        API Notes
        ---------
        If network not send, return with default network of the coin.
        You can get network and isDefault in networkList of a coin in the response of Get /sapi/v1/capital/config/getall (HMAC SHA256).

        Additional parameters:
        network: The network of the coin.
        withdrawOrderId: A unique id among withdrawals. Automatically generated if not sent.
        addressTag: Secondary address identifier for coins like XRP,XMR etc.
        name: Description of the address. Address book cap is 200, space in name should be encoded into %20

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/capital/withdraw/apply'
        inst.rtype = "POST"

        inst.payload = f'coin={coin}&amount={amount}&address={address}&transactionFeeFlag={str(transactionFeeFlag).lower()}&walletType={walletType}'

        inst.payload = inst.payload if not kwargs.get("network", False) else f'{inst.payload}&network={kwargs["network"]}'
        inst.payload = inst.payload if not kwargs.get("withdrawOrderId", False) else f'{inst.payload}&withdrawOrderId={kwargs["withdrawOrderId"]}'
        inst.payload = inst.payload if not kwargs.get("addressTag", False) else f'{inst.payload}&addressTag={kwargs["addressTag"]}'
        inst.payload = inst.payload if not kwargs.get("name", False) else f'{inst.payload}&name={kwargs["name"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def withdraw_history(cls, coin: str, status: int = 0, offset: int =0, limit: int = 500, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Fetch withdraw history.

        Parameters
        ----------
        coin : str
            The coin to withdraw.
        status : int, optional
            The status of the withdrawal, e.g., 0:Email Sent, 2:Awaiting Approval 3:Rejected 4:Processing 6:Completed. By default 0.
        limit : int, optional
            The maximum number of withdrawals to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters, such as 'idList', 'startTime', 'endTime'.

        API Notes
        ---------
        Network may not be in the response for old withdraw.
        Please notice the default startTime and endTime to make sure that time interval is within 0-90 days.
        If both startTime and endTimeare sent, time between startTimeand endTimemust be less than 90 days.
        If withdrawOrderId is sent, time between startTime and endTime must be less than 7 days.
        If withdrawOrderId is sent, startTime and endTime are not sent, will return last 7 days records by default.
        Maximum support idList number is 45.

        Additional parameters:
        idList: id list returned in the response of POST /sapi/v1/capital/withdraw/apply, separated by ",".
        startTime: The start time to fetch orders from.
        endTime: The end time to fetch orders until.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/capital/withdraw/history'
        inst.rtype = "GET"

        inst.payload = f'coin={coin}&status={status}&offset={offset}'

        inst.payload = inst.payload if not kwargs.get("idList", False) else f'{inst.payload}&idList={kwargs["idList"]}'
        inst.payload = inst.payload if not kwargs.get("startTime", False) else f'{inst.payload}&startTime={kwargs["startTime"]}'
        inst.payload = inst.payload if not kwargs.get("endTime", False) else f'{inst.payload}&endTime={kwargs["endTime"]}'
        inst.payload = inst.payload if not kwargs.get("withdrawOrderId", False) else f'{inst.payload}&withdrawOrderId={kwargs["withdrawOrderId"]}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def withdraw_address_list(cls, recvWindow: int = 5000) -> tuple:
        """
        Fetch withdraw address list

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
        inst.url = f'{inst._base_sapi}/capital/withdraw/address/list'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def withdraw_quota(cls) -> tuple:
        """
        Fetch withdraw quota.

        This method retrieves the withdrawal quota for the user's account.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/capital/withdraw/quota'
        inst.rtype = "GET"

        inst.payload = f'timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def deposit_history(cls, status: int = 0, offset: int = 0, limit: int = 500, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Fetch deposit history.

        Parameters
        ----------
        status : int, optional
            The status of the withdrawal, e.g., 0:Pending, 1:Success, 2:Rejected, 6:Credited but cannot withdraw, 7:Wrong Deposit, 8:Waiting user confirmation. By default 0.
        offset : int, optional
            The offset for the results, by default 0.
        limit : int, optional
            The maximum number of deposits to fetch. Default is 500; maximum is 1000.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters, such as 'coin', 'startTime', 'endTime', etc.

        API Notes
        ---------
        Please notice the default startTime and endTime to make sure that time interval is within 0-90 days.
        If both startTime and endTime are sent, time between startTime and endTime must be less than 90 days.

        Additional parameters:
        coin: The coin for which to fetch the deposit history.
        includeSource: Whether to include the source of the deposit.
        startTime: The start time to fetch deposits from.
        endTime: The end time to fetch deposits until.
        txid: The transaction ID of the deposit.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/capital/deposit/hisrec'
        inst.rtype = "GET"

        inst.payload = f'status={status}&offset={offset}'

        inst.payload = inst.payload if not kwargs.get("coin", False) else f'{inst.payload}&coin={kwargs["coin"]}'
        inst.payload = inst.payload if not kwargs.get("includeSource", False) else f'{inst.payload}&includeSource={kwargs["includeSource"]}'
        inst.payload = inst.payload if not kwargs.get("startTime", False) else f'{inst.payload}&startTime={kwargs["startTime"]}'
        inst.payload = inst.payload if not kwargs.get("endTime", False) else f'{inst.payload}&endTime={kwargs["endTime"]}'
        inst.payload = inst.payload if not kwargs.get("txid", False) else f'{inst.payload}&txid={kwargs["txid"]}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod #FIXME (400) Unfortunately, we are unable to provide services to users from our restricted countries (including IP addresses). With ESV#7 & #11
    def deposit_address(cls, coin: str, recvWindow: int = 5000, **kwargs) -> tuple:
        """
        Fetch deposit address with network.

        This method retrieves the deposit address for a specified coin, optionally including the network and amount details.

        Parameters
        ----------
        coin : str
            The coin for which to fetch the deposit address.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.
        **kwargs : dict, optional
            Additional parameters, such as 'network' and 'amount'.

        API Notes
        ---------
        If network is not sent, the default network of the coin will be used.
        You can get network and isDefault in networkList in the response of Get /sapi/v1/capital/config/getall (HMAC SHA256).
        Amount needs to be sent if using the LIGHTNING network.

        Additional parameters:
        network: The network of the coin.
        amount: The amount to be deposited.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/capital/deposit/address'
        inst.rtype = "GET"

        inst.payload = f'coin={coin}'

        inst.payload = inst.payload if not kwargs.get("network", False) else f'{inst.payload}&network={kwargs["network"]}'
        inst.payload = inst.payload if not kwargs.get("amount", False) else f'{inst.payload}&amount={kwargs["amount"]}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod #FIXME (400) Unfortunately, we are unable to provide services to users from our restricted countries (including IP addresses). With ESV#7 & #11
    def deposit_address_list(cls, coin: str, network: Optional[str] = None) -> tuple:
        """
        Fetch deposit address list with network.

        This method retrieves the deposit address list for a specified coin, optionally including the network details.

        Parameters
        ----------
        coin : str
            The coin for which to fetch the deposit address list.
        network : str, optional
            The network of the coin, by default None.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/capital/deposit/address/list'
        inst.rtype = "GET"

        inst.payload = f'coin={coin}'
        inst.payload = inst.payload if not network else f'{inst.payload}&network={network}'

        inst.payload = f'{inst.payload}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod #FIXME (500) An unknown error occurred while processing the request.
    def one_click_arrival_deposit_apply(cls, depositId: Optional[str] = None, txId: Optional[str] = None, **kwargs) -> tuple:
        """
        Apply deposit credit for expired address (One click arrival).

        This method allows users to apply for deposit credit for an expired address using either a deposit ID or a transaction ID. Additional parameters can be provided as keyword arguments.

        Parameters
        ----------
        depositId : str, optional
            The deposit ID for the expired address, by default None.
        txId : str, optional
            The transaction ID for the expired address, by default None.
        **kwargs : dict, optional
            Additional parameters, such as 'subAccountId', 'subUserId', etc.

        API Notes
        ---------
        Either depositId or txId must be specified.

        Additional parameters:
        subAccountId: Sub-accountId of Cloud user.
        subUserId: Sub-userId of parent user.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/capital/deposit/credit-apply'
        inst.rtype = "POST"
        
        inst.payload = "" if not depositId else f'depositId={depositId}'
        inst.payload = inst.payload if not (txId and not depositId) else f'txId={txId}'
        if depositId or txId:
            inst.payload = inst.payload if not kwargs.get("subAccountId", False) else f'{inst.payload}&subAccountId={kwargs["subAccountId"]}'
            inst.payload = inst.payload if not kwargs.get("subUserId", False) else f'{inst.payload}&subUserId={kwargs["subUserId"]}'
            
        payload_tail = f'timestamp={TimeStampMS.now()}'
        inst.payload = payload_tail if not inst.payload else f'{inst.payload}&{payload_tail}'
        inst.signature()

        return inst.submit()