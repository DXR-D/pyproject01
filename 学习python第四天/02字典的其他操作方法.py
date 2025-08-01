info =  {'name':'张三','age':18,'gender':'男','mobile':465463}
#通过key获取value
# res = info['name']
# print(res)

#通过字典get方法获取
res = info.get('name','1000')
print(res)

#获取字典所有的value
values = info.values()
print(values)


#获取字典所有key和value
items = info.items()
print(items)


#清空字典
info.clear()
print(info)