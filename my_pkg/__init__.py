from .utils import greet

__all__ = ["greet"]
def shout(name):
    return greet(name).upper()