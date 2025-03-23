from . import Binance

class Exchange(Binance):
    """_summary_

    Parameters
    ----------
    Binance : _type_
        _description_
    """

    @classmethod
    def info(cls):
        """
        Get request to retrieve exchange's information.

        Returns
        -------
        (int, dict)

            >    200 response
                    {
                        "timezone": "UTC",
                        "serverTime": 1565246363776,
                        "rateLimits": [
                            { 
                            //Defined in the `ENUM definitions` section under `Rate Limiters (rateLimitType)`.
                            //All limits are optional
                            }
                        ],
                        "exchangeFilters": [
                            //Defined in the `Filters` section.
                            //All filters are optional.
                        ],
                        "symbols": [
                            {
                                "symbol": "ETHBTC",
                                "status": "TRADING",
                                "baseAsset": "ETH",
                                "baseAssetPrecision": 8,
                                "quoteAsset": "BTC",
                                "quotePrecision": 8,
                                "quoteAssetPrecision": 8,
                                "orderTypes": [
                                    "LIMIT",
                                    "LIMIT_MAKER",
                                    "MARKET",
                                    "STOP_LOSS",
                                    "STOP_LOSS_LIMIT",
                                    "TAKE_PROFIT",
                                    "TAKE_PROFIT_LIMIT"
                                ],
                                "icebergAllowed": true,
                                "ocoAllowed": true,
                                "quoteOrderQtyMarketAllowed": true,
                                "allowTrailingStop": false,
                                "cancelReplaceAllowed": false,
                                "isSpotTradingAllowed": true,
                                "isMarginTradingAllowed": true,
                                "filters": [ 
                                    //These are defined in the Filters section.
                                    //All filters are optional
                                ],
                                "permissions": [
                                    "SPOT",
                                    "MARGIN"
                                ]
                            }
                        ]
                    }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/exchangeInfo'
        inst._method = 'GET'

        return inst._submit()