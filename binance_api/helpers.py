from datetime import datetime as dt


class TimeStampMS:
    """
    Class to provide the current timestamp in milliseconds.
    
    This class contains a static method to get the current time in milliseconds since the epoch.

    Methods
    -------
    now() -> int
        Returns the current timestamp in milliseconds.
    formatted_string(timestamp: int, format: str = "%Y-%m-%d %H:%M:%S.%f") -> str
        Converts a timestamp in milliseconds to a formatted date string.
    """

    @staticmethod
    def now() -> int:
        """Returns the current timestamp in milliseconds."""
        return int(dt.now().timestamp() * 1000)
    
    @staticmethod
    def formatted_string(timestamp: int, format: str = "%Y-%m-%d %H:%M:%S.%f") -> str:
        """
        Converts a timestamp in milliseconds to a formatted date string.

        Parameters
        ----------
        timestamp : int
            The timestamp in milliseconds to be converted.
        format : str, optional
            The format string to use for the date conversion, by default "%Y-%m-%d %H:%M:%S.%f"

        Returns
        -------
        str
            The formatted date string.
        """
        return dt.fromtimestamp(timestamp // 1000).strftime(format)