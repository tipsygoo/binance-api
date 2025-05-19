from typing import Optional

from binance_api.binance.auth import Binance
from binance_api.helpers import TimeStampMS


class Asset(Binance):
    """
    Represents the Asset management functionalities for the Binance API.

    This class provides various methods to interact with the Binance API for asset-related operations,
    such as fetching asset details, wallet balances, executing transfers, and more. It inherits from
    the Binance base class to utilize common API interaction methods.

    Inherits
    --------
    Binance : The base class for Binance API interactions.

    Methods
    -------
    asset_details(recvWindow: int = 5000) -> tuple:
        Fetch details of assets supported on Binance.
    wallet_balance(quoteAsset: str = "BTC", recvWindow: int = 5000) -> tuple:
        Fetch balance of a quote asset in your account's wallets.
    assets(asset: str = None, needBtcValuation: bool = False, recvWindow: int = 5000) -> tuple:
        Fetch information about an asset or all assets available on user's account.
    execute_universal_transfer(transferType: str, asset: str, amount: str, fromSymbol: str = None, toSymbol: str = None, recvWindow: int = 5000) -> tuple:
        Execute a universal transfer between accounts.
    universal_transfer_history(transferType: str, fromSymbol: str = None, toSymbol: str = None, startTime: int = None, endTime: int = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        Fetch the history of universal transfers between accounts.
    toggle_bnb_burn(spotBNBBurn: bool = None, interestBNBBurn: bool = None, recvWindow: int = 5000) -> tuple:
        Toggle BNB Burn On Spot Trade And Margin Interest.
    available_dust(accountType: str = "SPOT", recvWindow: int = 5000) -> tuple:
        Get assets that can be converted into BNB.
    dust_transfer(asset: str, accountType: str = "SPOT", recvWindow: int = 5000) -> tuple:
        Convert dust assets to BNB.
    dust_log(startTime: int = None, endTime: int = None, recvWindow: int = 5000) -> tuple:
        Retrieve the log for the last 100 dust transfers.
    dividend_record(asset: str, startTime: int = None, endTime: int = None, limit: int = 20, recvWindow: int = 5000) -> tuple:
        Retrieve asset dividend record.
    trade_fee(symbol: str, recvWindow: int = 5000) -> tuple:
        Query the commission fees for a symbol.
    funding_wallet(asset: str = None, needBtcValuation: bool = False, recvWindow: int = 5000) -> tuple:
        Get funding wallet balance.
    cloud_mining(startTime: int, endTime: int, tranId: int = None, clientTranId: str = None, asset: str = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        Retrieve the Cloud-Mining payment and refund history.
    delegation_history(email: str, startTime: int, endTime: int, type: str = None, asset: str = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        Query user delegation history.
    delist_schedule(recvWindow: int = 5000) -> tuple:
        Retrieve symbols delist schedule for spot market.
    open_symbols_for_trading() -> tuple:
        Get the list of symbols that are scheduled to be opened for trading in the spot market.
    """
    @classmethod
    def asset_details(cls, recvWindow: int = 5000) -> tuple:
        """
        Fetch details of assets supported on Binance.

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
        inst.url = f'{inst._base_sapi}/asset/assetDetail'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def wallet_balance(cls, quoteAsset: str = "BTC", recvWindow: int = 5000) -> tuple:
        """
        Fetch balance of a quote asset in your account's wallets.

        Parameters
        ----------
        quoteAsset : str, optional
            The ticker of the asset to fetch balance for, by default "BTC"
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/wallet/balance'
        inst.rtype = "GET"

        inst.payload = f'quoteAsset={quoteAsset}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def assets(cls, asset: Optional[str] = None, needBtcValuation: bool = False, recvWindow: int = 5000) -> tuple:
        """
        Fetch information about an asset or all assets available on user's account.

        Parameters
        ----------
        asset : str, optional
            The ticker of the asset, if not set, then query all assets with positive blance, by default None.
        needBtcValuation : bool, optional
            Whether need btc valuation or not, by default False.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/getUserAsset'
        inst.rtype = "GET"

        inst.payload = f'needBtcValuation={str(needBtcValuation).lower()}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod # FIXME permission error. Update API keys permissions to test? 
    def execute_universal_transfer(cls, transferType: str, asset: str, amount: str, fromSymbol: Optional[str] = None, toSymbol: Optional[str] = None, recvWindow: int = 5000) -> tuple:
        """
        Execute a universal transfer between accounts.

        Parameters
        ----------
        transferType : str
            The type of transfer to be executed.
        asset : str
            The ticker of the asset being transferred.
        amount : str
            The amount of funds to be transferred.
        fromSymbol : str, optional
            Must be sent when type are ISOLATEDMARGIN_MARGIN or ISOLATEDMARGIN_ISOLATEDMARGIN, by default None.
        toSymbol : str, optional
            Must be sent when type are MARGIN_ISOLATEDMARGIN or ISOLATEDMARGIN_ISOLATEDMARGIN, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        Available transfer types:
            MAIN_UMFUTURE Spot account transfer to USDⓈ-M Futures account
            MAIN_CMFUTURE Spot account transfer to COIN-M Futures account
            MAIN_MARGIN Spot account transfer to Margin (cross)account
            UMFUTURE_MAIN USDⓈ-M Futures account transfer to Spot account
            UMFUTURE_MARGIN USDⓈ-M Futures account transfer to Margin (cross) account
            CMFUTURE_MAIN COIN-M Futures account transfer to Spot account
            CMFUTURE_MARGIN COIN-M Futures account transfer to Margin(cross) account
            MARGIN_MAIN Margin (cross) account transfer to Spot account
            MARGIN_UMFUTURE Margin (cross) account transfer to USDⓈ-M Futures
            MARGIN_CMFUTURE Margin (cross) account transfer to COIN-M Futures
            ISOLATEDMARGIN_MARGIN Isolated margin account transfer to Margin (cross) account
            MARGIN_ISOLATEDMARGIN Margin (cross) account transfer to Isolated margin account
            ISOLATEDMARGIN_ISOLATEDMARGIN Isolated margin account transfer to Isolated margin account
            MAIN_FUNDING Spot account transfer to Funding account
            FUNDING_MAIN Funding account transfer to Spot account
            FUNDING_UMFUTURE Funding account transfer to UMFUTURE account
            UMFUTURE_FUNDING UMFUTURE account transfer to Funding account
            MARGIN_FUNDING MARGIN account transfer to Funding account
            FUNDING_MARGIN Funding account transfer to Margin account
            FUNDING_CMFUTURE Funding account transfer to CMFUTURE account
            CMFUTURE_FUNDING CMFUTURE account transfer to Funding account
            MAIN_OPTION Spot account transfer to Options account
            OPTION_MAIN Options account transfer to Spot account
            UMFUTURE_OPTION USDⓈ-M Futures account transfer to Options account
            OPTION_UMFUTURE Options account transfer to USDⓈ-M Futures account
            MARGIN_OPTION Margin (cross) account transfer to Options account
            OPTION_MARGIN Options account transfer to Margin (cross) account
            FUNDING_OPTION Funding account transfer to Options account
            OPTION_FUNDING Options account transfer to Funding account
            MAIN_PORTFOLIO_MARGIN Spot account transfer to Portfolio Margin account
            PORTFOLIO_MARGIN_MAIN Portfolio Margin account transfer to Spot account

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/transfer'
        inst.rtype = "POST"

        inst.payload = f'type={transferType}&asset={asset}&amount={amount}'
        if transferType in ["ISOLATEDMARGIN_MARGIN", "ISOLATEDMARGIN_ISOLATEDMARGIN"] and fromSymbol:
            inst.payload = f'{inst.payload}&fromSymbol={fromSymbol}'
        if transferType in ["MARGIN_ISOLATEDMARGIN", "ISOLATEDMARGIN_ISOLATEDMARGIN"] and toSymbol:
            inst.payload = f'{inst.payload}&toSymbol={toSymbol}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def universal_transfer_history(cls, transferType: str, fromSymbol: Optional[str] = None, toSymbol: Optional[str] = None, startTime: Optional[int] = None, endTime: Optional[int] = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        """
        Fetch the history of universal transfers between accounts.

        Parameters
        ----------
        transferType : str
            The type of transfer to be executed.
        fromSymbol : str, optional
            Must be sent when type are ISOLATEDMARGIN_MARGIN and ISOLATEDMARGIN_ISOLATEDMARGIN, by default None.
        toSymbol : str, optional
            Must be sent when type are MARGIN_ISOLATEDMARGIN and ISOLATEDMARGIN_ISOLATEDMARGIN, by default None.
        startTime : int, optional
            The start time for the query, by default None.
        endTime : int, optional
            The end time for the query, by default None.
        current : int, optional
            The current page number, by default 1.
        size : int, optional
            The number of records per page, by default 10, maximum is 100.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        Support query within the last 6 months only
        If startTimeand endTime not sent, return records of the last 7 days by default

        Available transfer types:
            MAIN_UMFUTURE Spot account transfer to USDⓈ-M Futures account
            MAIN_CMFUTURE Spot account transfer to COIN-M Futures account
            MAIN_MARGIN Spot account transfer to Margin (cross)account
            UMFUTURE_MAIN USDⓈ-M Futures account transfer to Spot account
            UMFUTURE_MARGIN USDⓈ-M Futures account transfer to Margin (cross) account
            CMFUTURE_MAIN COIN-M Futures account transfer to Spot account
            CMFUTURE_MARGIN COIN-M Futures account transfer to Margin(cross) account
            MARGIN_MAIN Margin (cross) account transfer to Spot account
            MARGIN_UMFUTURE Margin (cross) account transfer to USDⓈ-M Futures
            MARGIN_CMFUTURE Margin (cross) account transfer to COIN-M Futures
            ISOLATEDMARGIN_MARGIN Isolated margin account transfer to Margin (cross) account
            MARGIN_ISOLATEDMARGIN Margin (cross) account transfer to Isolated margin account
            ISOLATEDMARGIN_ISOLATEDMARGIN Isolated margin account transfer to Isolated margin account
            MAIN_FUNDING Spot account transfer to Funding account
            FUNDING_MAIN Funding account transfer to Spot account
            FUNDING_UMFUTURE Funding account transfer to UMFUTURE account
            UMFUTURE_FUNDING UMFUTURE account transfer to Funding account
            MARGIN_FUNDING MARGIN account transfer to Funding account
            FUNDING_MARGIN Funding account transfer to Margin account
            FUNDING_CMFUTURE Funding account transfer to CMFUTURE account
            CMFUTURE_FUNDING CMFUTURE account transfer to Funding account
            MAIN_OPTION Spot account transfer to Options account
            OPTION_MAIN Options account transfer to Spot account
            UMFUTURE_OPTION USDⓈ-M Futures account transfer to Options account
            OPTION_UMFUTURE Options account transfer to USDⓈ-M Futures account
            MARGIN_OPTION Margin (cross) account transfer to Options account
            OPTION_MARGIN Options account transfer to Margin (cross) account
            FUNDING_OPTION Funding account transfer to Options account
            OPTION_FUNDING Options account transfer to Funding account
            MAIN_PORTFOLIO_MARGIN Spot account transfer to Portfolio Margin account
            PORTFOLIO_MARGIN_MAIN Portfolio Margin account transfer to Spot account

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/transfer'
        inst.rtype = "GET"

        inst.payload = f'type={transferType}&current={current}&size={size}'
        if transferType in ["ISOLATEDMARGIN_MARGIN", "ISOLATEDMARGIN_ISOLATEDMARGIN"] and fromSymbol:
            inst.payload = f'{inst.payload}&fromSymbol={fromSymbol}'
        if transferType in ["MARGIN_ISOLATEDMARGIN", "ISOLATEDMARGIN_ISOLATEDMARGIN"] and toSymbol:
            inst.payload = f'{inst.payload}&toSymbol={toSymbol}'
        inst.payload = inst.payload if (not startTime and not endTime) else f'{inst.payload}&startTime={startTime}&endTime={endTime}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod # FIXME (400) Unfortunately, we are unable to provide services to users from our restricted countries (including IP addresses). VPN ESV #7 & #11
    def toggle_bnb_burn(cls, spotBNBBurn: Optional[bool] = None, interestBNBBurn: Optional[bool] = None, recvWindow: int = 5000) -> tuple:
        """
        Toggle BNB Burn On Spot Trade And Margin Interest

        Parameters
        ----------
        spotBNBBurn : bool, optional
            Determines whether to use BNB to pay for trading fees on SPOT, by default None.
        interestBNBBurn : bool, optional
            Determines whether to use BNB to pay for margin loan's interest, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        Either spotBNBBurn or interestBNBBurn must be sent.
        If both parameters are passed, they will be processed independently.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/bnbBurn'
        inst.rtype = "POST"

        inst.payload = "" if spotBNBBurn == None else f'spotBNBBurn={str(spotBNBBurn).lower()}'
        inst.payload = inst.payload if interestBNBBurn == None else f'{inst.payload}{"" if not inst.payload else "&"}interestBNBBurn={str(interestBNBBurn).lower()}'

        payload_tail = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.payload = payload_tail if not inst.payload else f'{inst.payload}&{payload_tail}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def available_dust(cls, accountType: str = "SPOT", recvWindow: int = 5000) -> tuple:
        """
        Get assets that can be converted into BNB

        Parameters
        ----------
        accountType : str, optional
            SPOT or MARGIN, by default "SPOT"
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/dust-btc'
        inst.rtype = "POST"

        inst.payload = f'accountType={accountType}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def dust_transfer(cls, asset: str, accountType: str = "SPOT", recvWindow: int = 5000) -> tuple:
        """
        Convert dust assets to BNB.

        Parameters
        ----------
        asset : str
            The asset being converted, i.e. BTC,USDT.
        accountType : str, optional
            SPOT or MARGIN, by default "SPOT"
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.

        Examples
        --------
        >>> Asset.dust_transfer("ETH")
        (200, {'totalTransfered': '0.00003678', 'totalServiceCharge': '0.00000073', 'transferResult': [{'tranId': 262632772596, 'fromAsset': 'ETH', 'amount': '0.00000925', 'transferedAmount': '0.00003678', 'serviceChargeAmount': '0.00000073', 'operateTime': 1747404151804}]})
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/dust'
        inst.rtype = "POST"

        inst.payload = f'asset={asset}&accountType={accountType}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def dust_log(cls, startTime: Optional[int] = None, endTime: Optional[int] = None, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the log for the last 100 dust transfers.

        Parameters
        ----------
        startTime : int, optional
            The start time for the query, by default None.
        endTime : int, optional
            The end time for the query, by default None.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/dribblet'
        inst.rtype = "GET"

        inst.payload = "" if not startTime else f'startTime={startTime}'
        inst.payload = inst.payload if not endTime else f'{inst.payload}{"" if not inst.payload else "&"}endTime={endTime}'

        payload_tail = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.payload = payload_tail if not inst.payload else f'{inst.payload}&{payload_tail}'
        inst.signature()

        return inst.submit()

    @classmethod
    def dividend_record(cls, asset: str, startTime: Optional[int] = 0, endTime: Optional[int] = 0, limit: int = 20, recvWindow: int = 5000) -> tuple:
        """
        Retrieve asset dividend record.

        Parameters
        ----------
        The query of the ass : str
            The ticker of the asset to retrieve the records for.
        startTime : int, optional
            The start time for the query, by default None.
        endTime : int, optional
            The end time for the query, by default None.
        limit : int, optional
            The amount of records to retrieve, max 500. By default 20.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/assetDividend'
        inst.rtype = "GET"

        inst.payload = f'asset={asset}'
        inst.payload = inst.payload if not startTime else f'{inst.payload}&startTime={startTime}'
        inst.payload = inst.payload if not endTime else f'{inst.payload}&endTime={endTime}'

        inst.payload = f'{inst.payload}&limit={limit}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def trade_fee(cls, symbol: str, recvWindow: int = 5000) -> tuple:
        """
        Query the comission fees for a symbol.

        Parameters
        ----------
        symbol : str
            The symbol to get the comissions for.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/tradeFee'
        inst.rtype = "GET"

        inst.payload = f'symbol={symbol}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def funding_wallet(cls, asset: Optional[str] = None, needBtcValuation: bool = False, recvWindow: int = 5000) -> tuple:
        """
        Get funding wallet balance.

        Parameters
        ----------
        asset : str, optional
            The asset to query. If not provided, all assets will be returned. By default None.
        needBtcValuation : bool, optional
            Whether need btc valuation or not, by default False.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/get-funding-asset'
        inst.rtype = "POST"

        inst.payload = f'needBtcValuation={str(needBtcValuation).lower()}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'

        inst.payload = f'{inst.payload}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()
    
    @classmethod
    def cloud_mining(cls, startTime: int, endTime: int, tranId: Optional[int] = None, clientTranId: Optional[str] = None, asset: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        """
        Retrieve the Cloud-Mining payment and refund history.

        Parameters
        ----------
        startTime : int
            The start time for the query, inclusive, in milliseconds.
        endTime : int
            The end time for the query, exclusive, in milliseconds.
        tranId : int, optional
            The transaction ID, by default None.
        clientTranId : str, optional
            The unique flag, by default None.
        asset : str, optional
            The asset to query. If not provided, all assets will be returned. By default None.
        current : int, optional
            The current page number, minimum value is 1. Default is 1.
        size : int, optional
            The number of records per page. Default is 10; maximum is 100.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        API Notes
        ---------
        The response types are 248 (payment) and 249 (refund). The return status 'S' means SUCCESS.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/ledger-transfer/cloud-mining/queryByPage'
        inst.rtype = "GET"

        inst.payload = f'startTime={startTime}&endTime={endTime}'
        inst.payload = inst.payload if not tranId else f'{inst.payload}&tranId={tranId}'
        inst.payload = inst.payload if not clientTranId else f'{inst.payload}&clientTranId={clientTranId}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'

        inst.payload = f'{inst.payload}&current={current}&size={size}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def delegation_history(cls, email: str, startTime: int, endTime: int, type: Optional[str] = None, asset: Optional[str] = None, current: int = 1, size: int = 10, recvWindow: int = 5000) -> tuple:
        """
        Query user delegation history.

        Parameters
        ----------
        email : str
            The email address associated with the user.
        startTime : int
            The start time for the query, in milliseconds.
        endTime : int
            The end time for the query, in milliseconds.
        type : str, optional
            The type of delegation, by default None.
        asset : str, optional
            The asset involved in the delegation, by default None.
        current : int, optional
            Current page, the minimum value is 1; by default 1.
        size : int, optional
            The page size. Default is 10; maximum is 100.
        recvWindow : int, optional
            The number of milliseconds after timestamp the request is valid for. Default is 5000; maximum is 60000.

        Returns
        -------
        tuple
            A tuple containing the response from the API.
        """
        inst = cls()
        inst.url = f'{inst._base_sapi}/asset/custody/transfer-history'
        inst.rtype = "GET"

        inst.payload = f'email={email}&startTime={startTime}&endTime={endTime}'
        inst.payload = inst.payload if not type else f'{inst.payload}&type={type}'
        inst.payload = inst.payload if not asset else f'{inst.payload}&asset={asset}'

        inst.payload = f'{inst.payload}&current={current}&size={size}&recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def delist_schedule(cls, recvWindow: int = 5000) -> tuple:
        """
        Retrieve symbols delist schedule for spot market.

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
        inst.url = f'{inst._base_sapi}/spot/delist-schedule'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()

    @classmethod
    def open_symbols_for_trading(cls, recvWindow: int = 5000) -> tuple:
        """
        Get the list of symbols that are scheduled to be opened for trading in the spot market.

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
        inst.url = f'{inst._base_sapi}/spot/open-symbol-list'
        inst.rtype = "GET"

        inst.payload = f'recvWindow={recvWindow}&timestamp={TimeStampMS.now()}'
        inst.signature()

        return inst.submit()