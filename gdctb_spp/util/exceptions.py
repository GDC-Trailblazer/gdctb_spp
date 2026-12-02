"""
This module provides errors/exceptions and warnings of general use.

Exceptions that are specific to a given package should **not** be here,
but rather in the particular package.

This code is based on that provided by SunPy see
    licenses/SUNPY.rst
"""

import warnings

__all__ = [
    "sppDeprecationWarning",
    "sppPendingDeprecationWarning",
    "sppUserWarning",
    "sppWarning",
    "warn_deprecated",
    "warn_user",
]


class sppWarning(Warning):
    """
    The base warning class from which all GDCTB SPP warnings should inherit.

    Any warning inheriting from this class is handled by the GDCTB SPP
    logger. This warning should not be issued in normal code. Use
    "sppUserWarning" instead or a specific sub-class.
    """


class sppUserWarning(UserWarning, sppWarning):
    """
    The primary warning class for GDCTB SPP.

    Use this if you do not need a specific type of warning.
    """


class sppDeprecationWarning(FutureWarning, sppWarning):
    """
    A warning class to indicate a deprecated feature.
    """


class sppPendingDeprecationWarning(PendingDeprecationWarning, sppWarning):
    """
    A warning class to indicate a soon-to-be deprecated feature.
    """


def warn_user(msg, stacklevel=1):
    """
    Raise a `sppUserWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, sppUserWarning, stacklevel + 1)


def warn_deprecated(msg, stacklevel=1):
    """
    Raise a `sppDeprecationWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, sppDeprecationWarning, stacklevel + 1)
