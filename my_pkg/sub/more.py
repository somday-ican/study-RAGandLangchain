from ..utils import greet


def shout(name):
    return greet(name).upper()


if __name__ == "__main__":
    print("more.py 直接被运行")
else:
    print(f"more.py 被导入, __name__ = {__name__}")
