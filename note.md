# 可变/不可变 + 引用 笔记

## 可变对象：list, dict, set —— 内容可改
## 不可变对象：int, str, tuple —— 内容不可改

## b = a 是贴标签（引用），不是复制 → id 相同
## 可变对象 b = a 后改 b，a 会跟着变
不可变对象b = a后改b是把b重新指向另外一个对象，所以a不会变

## 浅拷贝 copy.copy()：外层独立，内层共享
append的时候，如果操作list内部的list，就会同步到原list，所以尽量还是deepcopy
## 深拷贝 copy.deepcopy()：全部独立

## is 比身份（同一个对象），== 比值
int类型可能会是true
## 数字永远用 == 判断，别用 is
## is 只用于比较 None 或确认同一对象

Day 3:
python内置的装饰器@property就是负责把一个方法变为一个属性去调用的

