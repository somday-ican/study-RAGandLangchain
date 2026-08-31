def greet(name):
    return f"Hello, {name}!"
if __name__ == "__main__":
    print("utils.py 直接被运行")
else:
    print(f"utils.py 被导入, __name__ = {__name__}")