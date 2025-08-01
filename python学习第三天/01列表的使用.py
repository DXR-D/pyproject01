#定义列表,使用[]来表示，列表中的元素可以是任何数据类型，包括列表本身
li = ['张三',18,'male']
print (li)
print(type(li))
#索引：从列表获取数据
print(li[0])
print(li[2])
print(li[-1],li[-3])
#切片操作包含起始索引，不包含结束索引，取头不取尾
li2 = [11,22,33,44,55,66,77,88,99,'aa','bb']
res = li2[3:5]
print(res)
print((li2[3:6]))
#通过步长切片li[start:end:step]
res1 = li2[0:8:4]
print(res1)

