#绝对值
print(abs(-5))
#all判断所有元素是否为真
print(all([True,True,False]))
#any至少一个为真
print(any([True,True,False]))
#bin整数转为二进制
print(bin(65))
#bool将一个数据转换为bool值
print(bool(0))
print(bool(1))
#callable检查对象是否可调用（如函数、方法等）
print(callable(len))
print(callable(32))
#chr整数转换为对应的字符（ASC11,Unicode)
print(chr(5))
#dic创建一个字典
#dir返回对象的属性和方法列表
print(dir(list))
#divmod 同时返回商和余数
print(divmod(10,3))
#enumerate为可迭代对象生成索引和元素树
for index , value in enumerate(['a','b','c']):
    print(index,value)
#filter筛选符合条件的元素，返回过滤后的可迭代对象
numbers = [1,2,3,4,5,6]
even_numbers = filter(lambda x : x % 2 == 0,numbers)
print(list(even_numbers))
#isinstance检查对象是否为某个类的实例
print(isinstance(5,int))
print(isinstance("hello",str))
#len返回对象长度
#list将可迭代对象转换为列表
print(list("hello"))
#map对迭代对象中的每个元素应用指定的函数，并返回一个新的可迭代数
numbers = [1,2,3,4]
squared = map(lambda x: x**2,numbers)
print(list(squared))
#open打开一个文件，并返回文件对象
# with open('example.txt','r') as file:
#     content = file.read()
# print(content)
# pow幂运算
print(pow(2,3))
#round将数字四舍五入到指定小数位数
print(round(4.565,2))
#sorted返回排序后的一个列表
numbers= [1,5,6,4,3,2,8]
print(sorted(numbers))
#str将对象转换为字符串
print (str(100))
#sum求和
numbers= [1,5,6,4,3,2,8]
print(sum(numbers))



# #==========================filter:过滤器======================
# li = [11,22,33,55,66,77,88,99]
# def work(n):
#     return n<50
# #使用函数作为参数对列表进行过滤,返回一个迭代器对象
# res = filter(work,li)
# print(list(res))
# #匿名函数和filter进行过滤
# li = [11,22,33,55,66,77,88,99]
# res = filter(lambda x:x>50,li)
# print(list(res))



# 匿名函数
# """
# 语法结构：
# lambda:参数，参数：返回值
#
# """
# work = lambda a,b,c:a+b+c
# res = work(11,22,33)
# print(res)



#==================map===================
"""
参数1：处理函数
参数2：可迭代对象（列表、元组）

作用：
自动遍历可迭代对象，把遍历出来的数据当成参数去调用处理函数，把结果返回


"""
# ============================zip=====================
#对可迭代对象进行聚合
#作用1：对数据类型按照索引进行聚合
# li = [11,22,33,55,66,77,88,99]
# li2 = [111,222,333,555,666,777,888,999]
# li3 = [1111,2222,3333,5555,6666,7777,8888,9999]
# res =zip(li,li2,li3)
# print(list(res))

li=['name','age','sex']
value=['wula',18,'rabbit']
res= dict(zip(li,value))
print(res)

