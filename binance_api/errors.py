class APIError(Exception):
    """Raised when the API returns an error response."""
    def __init__(self, status, message):
        self.status = status
        self.message = message
        super().__init__(f"API Error {status}: {message}")

class NetworkError(Exception):
    """Raised when there is a network failure."""
    pass