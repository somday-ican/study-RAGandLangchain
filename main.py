import sys
print("Python 会从这些路径找模块：")
for p in sys.path[:3]:
    print("  ", p)

from my_pkg import utils
from my_pkg.sub.more import shout
print(utils.greet("小美"))
print(shout("小美"))
if __name__ == "__main__":
    print("main.py 直接被运行")