
#todo:绝对路径操作

#在表示路径的时候，字符串前面需要加一个r，来关闭转义
# file = r"D:\pythoncode\pyproject01\python学习第三天\01列表的使用.py"
# with open(file,'r',encoding='utf-8') as f:
#     content = f.read()
#     print(content)

#todo：相对路径
file = r'..\07面向对象\01类的定义.py'
# file = r'..\python学习第三天\01列表的使用.py'
with open(file,'r',encoding='utf-8') as f:
    content = f.read()
    print(content)