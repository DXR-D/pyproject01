#字符串格式化输出
name='小猪佩奇'
age =  108
height = 889.1244555

#使用f表达式

formatted_str = f'姓名: {name}, 年龄: {age}, 身高: {height:.5f} cm'
print(formatted_str)

#使用format格式化输出
res = '姓名: {}, 年龄: {}, 身高: {:.2f} cm'.format(name, age, height)
res = '姓名：{}，年龄:{}, 身高:{:.2f}cm'.format(name,age,height)
print(res)
