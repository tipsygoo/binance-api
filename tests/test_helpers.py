import time
import pytest

from datetime import datetime
from binance_api.helpers import TimeStampMS


def test_now_returns_integer_timestamp():
    """Test that now() returns an integer timestamp in milliseconds."""
    timestamp = TimeStampMS.now()
    
    # Check that the result is an integer
    assert isinstance(timestamp, int)
    
    # Check that the timestamp is recent (within 10 seconds of current time)
    current_time_ms = int(time.time() * 1000)
    assert abs(timestamp - current_time_ms) < 10000

def test_formatted_string_with_default_format():
    """Test that formatted_string() correctly formats a timestamp with the default format."""
    # Create a known timestamp (January 1, 2023 12:34:56.789)
    test_timestamp = 1672576496789  # milliseconds
    
    formatted = TimeStampMS.formatted_string(test_timestamp)
    
    # The default format is "%Y-%m-%d %H:%M:%S.%f"
    expected = datetime.fromtimestamp(test_timestamp // 1000).strftime("%Y-%m-%d %H:%M:%S.%f")
    assert formatted == expected

def test_formatted_string_with_custom_format():
    """Test that formatted_string() correctly formats a timestamp with a custom format."""
    # Create a known timestamp (January 1, 2023 12:34:56.789)
    test_timestamp = 1672576496789  # milliseconds
    custom_format = "%d/%m/%Y %H:%M"
    
    formatted = TimeStampMS.formatted_string(test_timestamp, custom_format)
    
    expected = datetime.fromtimestamp(test_timestamp // 1000).strftime(custom_format)
    assert formatted == expected

def test_formatted_string_with_zero_timestamp():
    """Test that formatted_string() handles a zero timestamp correctly."""
    timestamp = 0
    formatted = TimeStampMS.formatted_string(timestamp)
    
    # Zero timestamp corresponds to the epoch (January 1, 1970)
    expected = datetime.fromtimestamp(0).strftime("%Y-%m-%d %H:%M:%S.%f")
    assert formatted == expected

def test_formatted_string_with_negative_timestamp():
    """Test that formatted_string() handles a negative timestamp correctly."""
    # Negative timestamp (before epoch)
    timestamp = -86400000  # One day before epoch in milliseconds
    
    # This might raise an exception on some platforms that don't support dates before epoch
    # We'll handle both possibilities
    try:
        formatted = TimeStampMS.formatted_string(timestamp)
        expected = datetime.fromtimestamp(timestamp // 1000).strftime("%Y-%m-%d %H:%M:%S.%f")
        assert formatted == expected
    except (ValueError, OSError):
        # On platforms that don't support dates before epoch, we'll skip this test
        pytest.skip("Platform doesn't support dates before epoch")

def test_formatted_string_with_very_large_timestamp():
    """Test that formatted_string() handles a very large timestamp."""
    # A timestamp far in the future (year 2100)
    timestamp = 4102444800000  # January 1, 2100 in milliseconds
    
    formatted = TimeStampMS.formatted_string(timestamp)
    
    # Convert to expected format
    expected = datetime.fromtimestamp(timestamp // 1000).strftime("%Y-%m-%d %H:%M:%S.%f")
    assert formatted == expected