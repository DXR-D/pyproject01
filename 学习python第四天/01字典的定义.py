#字典：dict类型类型
#数据格式：{key:value,key2:v2]
info =  {'name':'张三','age':18,'gender':'男','mobile':465463}


# #获取字典数据,字典数据key唯一
# print(info['name'])
# print(info['mobile'])

#往字典中添加数据(通过k赋值，往字典中添加键值对）
info['address']= 'beijing'
print(info)

#往字典中添加多个键值对
info.update({'aa':111,'bb':222})
print(info)

#修改
info['name']='乌萨奇'
print(info)

#删除
#1.del删除指定的key
del info['name']
print(info)
#2.pop()删除指定的key
info.pop('age')
print(info)
#3.popitem()删除最后一个键值对
info.popitem()
print(info)





