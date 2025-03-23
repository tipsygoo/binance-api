import pytest
from binance_api.errors import APIError, NetworkError

def test_api_error():
    error = APIError(404, "Not Found")
    
    assert error.status == 404
    assert error.message == "Not Found"
    assert str(error) == "API Error 404: Not Found"

def test_network_error():
    with pytest.raises(NetworkError, match="Network connection failed"):
        raise NetworkError("Network connection failed")