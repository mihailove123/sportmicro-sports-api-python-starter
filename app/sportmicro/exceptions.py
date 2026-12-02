class SportmicroError(Exception):
    """Base exception for Sportmicro integration failures."""


class SportmicroConfigurationError(SportmicroError):
    """Raised when required application configuration is missing or invalid."""


class SportmicroAPIError(SportmicroError):
    def __init__(self, message: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code
