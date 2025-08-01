name = '张三'
desc1='我的名字叫做'
age = 18
desc2='我的年龄是'
res = desc1  + name +desc2+ str(age)
print (res)

#方式二：字符串join方法
res = ','.join(['zhangsan','lisi','wangw'])
print(res)
