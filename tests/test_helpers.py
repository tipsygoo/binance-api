import time
import pytest

from datetime import datetime
from dateutil import parser
from binance_api.helpers import TimeStampMS


def test_now_returns_integer_timestamp():
    """Test that now() returns an integer timestamp in milliseconds."""
    timestamp = TimeStampMS.now()
    
    # Check that the result is an integer
    assert isinstance(timestamp, int)
    
    # Check that the timestamp is recent (within 10 seconds of current time)
    current_time_ms = int(time.time() * 1000)
    assert abs(timestamp - current_time_ms) < 10000

def test_to_str_with_default_format():
    """Test that to_str() correctly formats a timestamp with the default format."""
    # Create a known timestamp (January 1, 2023 12:34:56.789)
    test_timestamp = 1672576496789  # milliseconds
    
    formatted = TimeStampMS.to_str(test_timestamp)
    
    # The default format is "%Y-%m-%d %H:%M:%S.%f"
    expected = datetime.fromtimestamp(test_timestamp // 1000).strftime("%Y-%m-%d %H:%M:%S.%f")
    assert formatted == expected

def test_to_str_with_custom_format():
    """Test that to_str() correctly formats a timestamp with a custom format."""
    # Create a known timestamp (January 1, 2023 12:34:56.789)
    test_timestamp = 1672576496789  # milliseconds
    custom_format = "%d/%m/%Y %H:%M"
    
    formatted = TimeStampMS.to_str(test_timestamp, custom_format)
    
    expected = datetime.fromtimestamp(test_timestamp // 1000).strftime(custom_format)
    assert formatted == expected

def test_to_str_with_zero_timestamp():
    """Test that to_str() handles a zero timestamp correctly."""
    timestamp = 0
    formatted = TimeStampMS.to_str(timestamp)
    
    # Zero timestamp corresponds to the epoch (January 1, 1970)
    expected = datetime.fromtimestamp(0).strftime("%Y-%m-%d %H:%M:%S.%f")
    assert formatted == expected

def test_to_str_with_negative_timestamp():
    """Test that to_str() handles a negative timestamp correctly."""
    # Negative timestamp (before epoch)
    timestamp = -86400000  # One day before epoch in milliseconds
    
    # This might raise an exception on some platforms that don't support dates before epoch
    # We'll handle both possibilities
    try:
        formatted = TimeStampMS.to_str(timestamp)
        expected = datetime.fromtimestamp(timestamp // 1000).strftime("%Y-%m-%d %H:%M:%S.%f")
        assert formatted == expected
    except (ValueError, OSError):
        # On platforms that don't support dates before epoch, we'll skip this test
        pytest.skip("Platform doesn't support dates before epoch")

def test_to_str_with_very_large_timestamp():
    """Test that to_str() handles a very large timestamp."""
    # A timestamp far in the future (year 2100)
    timestamp = 4102444800000  # January 1, 2100 in milliseconds
    
    formatted = TimeStampMS.to_str(timestamp)
    
    # Convert to expected format
    expected = datetime.fromtimestamp(timestamp // 1000).strftime("%Y-%m-%d %H:%M:%S.%f")
    assert formatted == expected

def test_str_to_timestamp_valid_date():
    """Test that str_to_timestamp correctly converts a valid date string."""
    # Test with a standard date format
    date_str = "2023-01-15 12:30:45"
    timestamp = TimeStampMS.str_to_timestamp(date_str)
    
    # Calculate expected timestamp
    expected = int(parser.parse(date_str).timestamp() * 1000)
    assert timestamp == expected
    assert isinstance(timestamp, int)

def test_str_to_timestamp_iso_format():
    """Test that str_to_timestamp correctly converts an ISO format date string."""
    # Test with ISO format
    date_str = "2023-01-15T12:30:45.123Z"
    timestamp = TimeStampMS.str_to_timestamp(date_str)
    
    # Calculate expected timestamp
    expected = int(parser.parse(date_str).timestamp() * 1000)
    assert timestamp == expected

def test_str_to_timestamp_with_timezone():
    """Test that str_to_timestamp correctly handles dates with timezone information."""
    # Test with timezone
    date_str = "2023-01-15 12:30:45+02:00"
    timestamp = TimeStampMS.str_to_timestamp(date_str)
    
    # Calculate expected timestamp
    expected = int(parser.parse(date_str).timestamp() * 1000)
    assert timestamp == expected

def test_str_to_timestamp_different_formats():
    """Test that str_to_timestamp correctly handles different date formats."""
    # Test various date formats
    date_formats = [
        "Jan 15, 2023",
        "15/01/2023",
        "2023.01.15",
        "15-Jan-2023 12:30:45"
    ]
    
    for date_str in date_formats:
        timestamp = TimeStampMS.str_to_timestamp(date_str)
        expected = int(parser.parse(date_str).timestamp() * 1000)
        assert timestamp == expected

def test_str_to_timestamp_invalid_date():
    """Test that str_to_timestamp raises an appropriate exception for invalid date strings."""
    # Test with invalid date
    with pytest.raises(ValueError):
        TimeStampMS.str_to_timestamp("not a date")