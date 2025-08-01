#join拼接字符串
ss = ['nihao','python','java']
res = '*'.join(ss)
print(res)
abc = ' '.join(ss)
print(abc)
#split分割字符串
code = 'name=zhangsan;age=18'
res2 = code.split(';')
print(res2)
#replace方法：替换字符串
s = '123456789agsdjgsd'
res3 = s.replace('789','999')
print(res3)
#strip方法去掉字符串首尾的空格（也可以去除自定字符）
sss = '      fuck    '
res4 = sss.strip()
print(res4)
ssss = '**********  fuck ********'
res5 = ssss.strip('*')
print(res5)
#将字符串中的小写转换为大写
s6 = 'fuck'
res6 = s6.upper()
print(res6)
#将字符串小写转大写
s7 = 'FUCK'
print((s7.lower()))
#字符的查找方法find,返回找到的下标的位置
s8 = '123456789'
res8 = s8.find('9')
print(res8)
#count计数某个字符
s9='1234568888999999144'
res9 = s9.count('9')
print(res9)