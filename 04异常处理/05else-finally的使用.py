a = 10
b = '22'

try:
    c = a + b
except Exception   as e:
    print("代码执行出错")
else:
    print("m没有错")
finally:
    #无论有没有错都会执行，在里面会放一些清理的代码
    print("是finally中的代码")




    # 文件不存在而导致的错误处理
try:
    with open('file.txt', 'r') as file:  # 打开文件，模式 'r' 表示只读
        data = file.read()  # 读取文件内容
except FileNotFoundError as e:  # 如果文件没有找到
    with open('file.txt', 'w') as file: 
        pass