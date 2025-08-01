#在哪个命名空间定义的变量，就只能在哪个命名空间使用
#直接定义在文件的变量叫做全局变量
a=100
def work():
    #定义在函数内部的变量叫做局部变量
    b=200
    print(b)
    def demo():
        c=300
        print(b)
        print(a)


work()
print(a)
