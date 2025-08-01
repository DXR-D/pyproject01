li = [11,22,33,44,55,66,77,88,99]
#修改44为999
#通过索引修改
li[3]=999
print(li)
#往列表添加数据
li1 = [11,22,33,44]
#1.append,往列表末尾添加数据
li1.append(55)
print(li1)
#2.insert指定索引位置加数据
li2=[22,33,44,55,66,77,88,99]
li2.insert(2,55)
print(li2)
#3.extend在后面加多个数据
li3=[66,77,88,99]
li3.extend([66,77])
print(li3)
#删除列表中的数据
#1.del,删除指定索引的数据
li4 = [6,5,4,3,2,1]
del li4[0]
print(li4)
#2.remove:删除指定数据
li4.remove(5)
print(li4)
#pop删除指定索引的数据，并返回删除的数据
data = li4.pop(0)
print(li4,data)
#列表的查询操作
li5 = [8,9,10,11,12,13]
#index：查询指定数据在列表中的索引，数据不存在，报错
res2 = li5.index(9)
print(res2)
#count,查询数据在列表中的个数
