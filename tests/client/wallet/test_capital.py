import os
from unittest.mock import patch, MagicMock

from binance_api.client.wallet.capital import Capital


class TestCapital:
    """Test suite for the Capital class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Mock environment variables
        self.mock_env = {
            "BINANCE_API": "api/v3",
            "BINANCE_SAPI": "sapi/v1",
            "BINANCE_API_BASE_URL": "https://api.binance.com",
            "BINANCE_PUBLIC_KEY": "test_public_key",
            "BINANCE_SECRET_KEY": "test_secret_key",
            "URL_CONNECT_TIMEOUT": "1",
            "URL_READ_TIMEOUT": "4"
        }
        
        # Apply environment variable patches
        for key, value in self.mock_env.items():
            os.environ[key] = value

    def teardown_method(self):
        """Clean up after each test method."""
        # Remove test environment variables
        for key in self.mock_env.keys():
            if key in os.environ:
                del os.environ[key]

    @patch('binance_api.helpers.TimeStampMS.now')
    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_all_coins_info(self, mock_timeout, mock_pool_manager, mock_timestamp):
        """Test all_coins_info method."""
        # Set up mock timestamp
        mock_timestamp.return_value = 1234567890123
        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''[
            {
                "coin": "BTC",
                "depositAllEnable": true,
                "free": "0.00000000",
                "freeze": "0.00000000",
                "ipoable": "0.00000000",
                "ipoing": "0.00000000",
                "isLegalMoney": false,
                "locked": "0.00000000",
                "name": "Bitcoin",
                "networkList": [
                    {
                        "addressRegex": "^(bc1|[13])[a-zA-HJ-NP-Z0-9]{25,39}$",
                        "coin": "BTC",
                        "depositEnable": true,
                        "isDefault": true,
                        "memoRegex": "",
                        "minConfirm": 1,
                        "name": "BTC",
                        "network": "BTC",
                        "resetAddressStatus": false,
                        "specialTips": "",
                        "unLockConfirm": 2,
                        "withdrawEnable": true,
                        "withdrawFee": "0.00050000",
                        "withdrawIntegerMultiple": "0.00000001",
                        "withdrawMax": "2.00000000",
                        "withdrawMin": "0.00100000",
                        "sameAddress": true
                    }
                ],
                "storage": "0.00000000",
                "trading": true,
                "withdrawAllEnable": true,
                "withdrawing": "0.00000000"
            }
        ]'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Capital.all_coins_info()

        # Verify the results
        assert status == 200
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["coin"] == "BTC"
        assert data[0]["name"] == "Bitcoin"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "/capital/config/getall?recvWindow=5000" in args[1]
        assert "&timestamp=1234567890123" in args[1]
        assert "&signature=" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]
        assert kwargs["headers"]["X-MBX-APIKEY"] == "test_public_key"

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_withdraw(self, mock_timeout, mock_pool_manager):
        """Test withdraw method."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '{"id":"7213fea8e94b4a5593d507237e5a555b"}'

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Capital.withdraw(
            coin="BTC", 
            amount="0.01", 
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            network="BTC"
        )

        # Verify the results
        assert status == 200
        assert data["id"] == "7213fea8e94b4a5593d507237e5a555b"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "POST"
        assert "capital/withdraw/apply" in args[1]
        assert "coin=BTC" in args[1]
        assert "amount=0.01" in args[1]
        assert "address=1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa" in args[1]
        assert "network=BTC" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_withdraw_history(self, mock_timeout, mock_pool_manager):
        """Test withdraw_history method."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''[
            {
                "id": "7213fea8e94b4a5593d507237e5a555b",
                "amount": "0.00100000",
                "transactionFee": "0.00050000",
                "coin": "BTC",
                "status": 6,
                "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "txId": "0xaad4654a3234aa6118af9b4b335f5ae81c360b2394721c019b5d1e75328b09f3",
                "applyTime": "2021-04-07 09:26:53",
                "network": "BTC",
                "transferType": 0,
                "info": "Withdraw via API",
                "confirmNo": 6,
                "walletType": 1,
                "txKey": ""
            }
        ]'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Capital.withdraw_history(coin="BTC")

        # Verify the results
        assert status == 200
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["coin"] == "BTC"
        assert data[0]["status"] == 6
        assert data[0]["network"] == "BTC"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "capital/withdraw/history" in args[1]
        assert "coin=BTC" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_withdraw_address_list(self, mock_timeout, mock_pool_manager):
        """Test withdraw_address_list method."""
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''[
            {
                "id": "1234",
                "coin": "BTC",
                "network": "BTC",
                "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "tag": "",
                "addressName": "Bitcoin Address",
                "createTime": 1677777777000,
                "updateTime": 1677777777000
            }
        ]'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Capital.withdraw_address_list()

        # Verify the results
        assert status == 200
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["coin"] == "BTC"
        assert data[0]["address"] == "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "capital/withdraw/address/list" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_withdraw_quota(self, mock_timeout, mock_pool_manager):
        """Test withdraw_quota method."""        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''{
            "coin": "BTC",
            "withdrawLimit": "2.00000000",
            "withdrawLimitRemaining": "1.99900000",
            "timestamp": 1677777777000
        }'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Capital.withdraw_quota()

        # Verify the results
        assert status == 200
        assert data["coin"] == "BTC"
        assert data["withdrawLimit"] == "2.00000000"
        assert data["withdrawLimitRemaining"] == "1.99900000"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "capital/withdraw/quota" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_deposit_history(self, mock_timeout, mock_pool_manager):
        """Test deposit_history method."""        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''[
            {
                "id": "769800519366885376",
                "amount": "0.00100000",
                "coin": "BTC",
                "network": "BTC",
                "status": 1,
                "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "addressTag": "",
                "txId": "0xaad4654a3234aa6118af9b4b335f5ae81c360b2394721c019b5d1e75328b09f3",
                "insertTime": 1677777777000,
                "transferType": 0,
                "confirmTimes": "1/1",
                "unlockConfirm": 2,
                "walletType": 0
            }
        ]'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Call the method
        status, data = Capital.deposit_history(coin="BTC")

        # Verify the results
        assert status == 200
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["coin"] == "BTC"
        assert data[0]["status"] == 1
        assert data[0]["network"] == "BTC"

        # Verify the mock was called correctly
        mock_http.request.assert_called_once()
        args, kwargs = mock_http.request.call_args
        assert args[0] == "GET"
        assert "capital/deposit/hisrec" in args[1]
        assert "coin=BTC" in args[1]
        assert "X-MBX-APIKEY" in kwargs["headers"]

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_deposit_address(self, mock_timeout, mock_pool_manager):
        """Test deposit_address method."""        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''{
            "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            "coin": "BTC",
            "tag": "",
            "url": "https://btc.com/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
        }'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Patch the submit method to return the expected response
        with patch.object(Capital, 'submit', return_value=(200, {
            "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            "coin": "BTC",
            "tag": "",
            "url": "https://btc.com/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
        })):
            # Call the method
            result = Capital.deposit_address(coin="BTC")

            # Verify the results
            assert result == (200, {
                "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "coin": "BTC",
                "tag": "",
                "url": "https://btc.com/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
            })

    @patch('urllib3.PoolManager')
    @patch('urllib3.Timeout')
    def test_deposit_address_list(self, mock_timeout, mock_pool_manager):
        """Test deposit_address_list method."""        
        # Set up mock response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.data.decode.return_value = '''[
            {
                "coin": "BTC",
                "network": "BTC",
                "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "tag": "",
                "url": "https://btc.com/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "insertTime": 1677777777000
            }
        ]'''

        # Configure the mock timeout
        mock_timeout_instance = MagicMock()
        mock_timeout.return_value = mock_timeout_instance

        # Configure the mock pool manager
        mock_http = MagicMock()
        mock_http.request.return_value = mock_response
        mock_pool_manager.return_value = mock_http

        # Patch the submit method to return the expected response
        with patch.object(Capital, 'submit', return_value=(200, [
            {
                "coin": "BTC",
                "network": "BTC",
                "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "tag": "",
                "url": "https://btc.com/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                "insertTime": 1677777777000
            }
        ])):
            # Call the method
            result = Capital.deposit_address_list(coin="BTC")
            
            # Verify the results
            assert result == (200, [
                {
                    "coin": "BTC",
                    "network": "BTC",
                    "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                    "tag": "",
                    "url": "https://btc.com/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
                    "insertTime": 1677777777000
                }
            ])