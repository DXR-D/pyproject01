s = 'q94yiasdhkkk4hujf'
print(type(s))
#str可以定义字符串（）
s1 = str()
print(s1, type(s1))
#字符串的切片和索引取值
#正向索引从0开始：s[2]获取第三个字符
#反向索引：从-1开始，例如s[-1]获取最后一个字符
print(s[4])#第五个i
print(s[-1])#倒数第一个
#切片
#通过索引值获取字符串部分内容
s = 'pythonfuckyou'
print (s[6:11])

#切片步长包含起始索引不包含结束索引
s2 = '123456789'
print(s2[0:5:2])

