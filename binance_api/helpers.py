from dateutil import parser
from datetime import datetime as dt


class TimeStampMS:
    """
    Class to provide the current timestamp in milliseconds.
    
    This class contains a static method to get the current time in milliseconds since the epoch.
    
    Methods
    -------
    now() -> int
        Returns the current timestamp in milliseconds.
    to_str(timestamp: int, format: str = "%Y-%m-%d %H:%M:%S.%f") -> str
        Converts a timestamp in milliseconds to a formatted date string.
    str_to_timestamp(date: str) -> int
        Converts a date string to timestamp in milliseconds.
    """
    @staticmethod
    def now() -> int:
        """
        Generates the current timestamp in milliseconds.
        
        Returns
        -------
        int
            The current timestamp in milliseconds.
        """
        return int(dt.now().timestamp() * 1000)
    
    @staticmethod
    def to_str(timestamp: int, format: str = "%Y-%m-%d %H:%M:%S.%f") -> str:
        """
        Converts a timestamp in milliseconds to a formatted date string.
        
        Parameters
        ----------
        timestamp : int
            The timestamp in milliseconds to be converted.
        format : str, optional
            The format string to use for the date conversion, ISO format by default "%Y-%m-%d %H:%M:%S.%f".
        
        Returns
        -------
        str
            The formatted date string.
        """
        return dt.fromtimestamp(timestamp // 1000).strftime(format)
    
    @staticmethod
    def str_to_timestamp(date: str) -> int:
        """
        Converts a date string to timestamp in milliseconds.
        
        Parameters
        ----------
        date : str
            The date string to be converted
        
        Returns
        -------
        int
            The timestamp in milliseconds.
        """
        return  int(parser.parse(date).timestamp() * 1000)