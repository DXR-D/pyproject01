# 场景一：for 循环遍历字符串
s = 'python nihao'
for i in s:
    print(i)

# 场景二：for 循环遍历列表
li = [11, 22, 33, 44, 55]
for i in li:
    print(i)
#场景三：for循环遍历字典
# 1、直接遍历字典，遍历出来的是字典的键
dic = {'name': 'tom', 'age': 18, 'sex': '男'}
for i in dic:
    print(i)

# 2、遍历字典的值，使用字典的values()方法先获取到所有的值，再进行遍历
for i in dic.values():
    print(i)

# 3、遍历字典的键值对，使用字典的items()方法获取到所有的键值对，再进行遍历
for k, v in dic.items():
    print(k, v)

# 4.for循环遍历元组
t = (11, 22, 33, 44, 55, 66)
for i in t:
     print('遍历出来的i:', i)
# 5.for循环遍历集合：
t = {11, 22, 33, 44, 55, 66}
for i in t:
    print('遍历出来的i:', i)