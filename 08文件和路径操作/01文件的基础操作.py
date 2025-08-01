#打开文件
f = open(file='笔记.txt',mode='r',encoding='utf-8')

#方法一：read()读取文件中的全部内容
# content = f.read()
# print("内容如下",content)
#方法二：readline()读取一行
content2 = f.readline()
print("内容如下",content2)
#readlines():读取全部内容，以列表的方式返回
content3 = f.readlines()
print("内容如下",content3)
#关闭文件
f.close()