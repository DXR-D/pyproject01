# f = open('ys.png',"rb")
# print(f.read())
# f.close()



# 以二进制读取模式打开源文件
with open('yy.ncm', 'rb') as file:
    content = file.read()

# 以二进制写入模式打开目标文件并写入内容
with open('yy1.ncm', 'wb') as file:
    file.write(content)


