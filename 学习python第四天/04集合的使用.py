# 集合使用大括号 {} 定义的数据结构。
# 集合中的数据结构为 {value1, value2, ...}。
# 集合不支持索引取值。
# 创建空集合需使用 set()。
# 集合中的元素是唯一的（自动去重）。
# 集合中的元素是无序的。

# 创建一个包含不同数据类型的集合
s = {11, 22, 33, 44}

# 基本操作

# 1. 添加元素：使用 add() 方法向集合中添加单个元素。
s.add(77)
print(s)  # 输出: {11, 22, 33, 44, 77}

# 2. 删除元素：随机删除一个元素使用 pop() 方法。若集合为空，将引发 KeyError。
removed_element = s.pop()
print(removed_element)
print(s)

#定义集合
set1 = set()#空集合
set2 = {11,22,33,44,55,66,77,88}
print(set2,type(set2))
#特点：1.自动去重2.数据是无序的
set3 = {11,22,11,22,33,44,55,66,88,9999,111,22,33}
print(set3)

#集合的增删改查
set4 = {11,22,33,44}
#往集合中添加数据
set4.add(55)
print(set4)
#pop删除集合中的任一数据
res = set4.pop()
print(res)
print(set4)
#remove(item)删除集合中的指定数据
res1 = set4.remove(11)
print(set4)
#删除集合中指定的数据数据不存在报错
set4.discard(22)
print(set4)

