import os

#相对路径转换为绝对路径
res= os.path.abspath(r'..\07面向对象')
print(res)
#从路径中获取文件名
path = r'D:\pythoncode\pyproject01\07面向对象\04单继承和多继承.py'
res = os.path.basename(path)
print(res)
#获取文件的所在目录
path = r'D:\pythoncode\pyproject01\07面向对象\04单继承和多继承.py'
res = os.path.dirname(path)
print(res)
#判断一个路径是否有效
path = r'D:\pythoncode\pyproject01\07面向对象\04单继承和多继承.py'
res = os.path.exists(path)
print(res)
#判断一个路径是否为绝对路径
path = r'..\07面向对象\04单继承和多继承.py'
res = os.path.isabs(path)
print(res)
path = r'D:\pythoncode\pyproject01\07面向对象\04单继承和多继承.py'
res = os.path.isabs(path)
print(res)