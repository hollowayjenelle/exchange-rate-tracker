"""Fetch daily USD exchange rates and store them in MongoDB."""

from .exchangerate import exchange_rate

__all__ = ["exchange_rate"]
__version__ = "0.1.0"