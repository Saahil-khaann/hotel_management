from fastapi import HTTPException as FastAPIHTTPException


class HTTPException(FastAPIHTTPException):
    """HTTP exception wrapper for global handling."""
    pass
