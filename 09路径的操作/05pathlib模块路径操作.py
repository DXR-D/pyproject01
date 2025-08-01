from pathlib import Path
#通过相对路径去创建path对象
#创建一个path对象
path = Path(',')
#获取路径对象的绝对路径
print(path.absolute())
#通过绝对路径去创建path对象
path2 = Path(r'D:\pythoncode\pyproject01\09路径的操作')
print(path2)
#1.获取路径对象的绝对路径
print(path.absolute())
#2.路径拼接
file_path = path2/'01绝对路径和相对路径.py'
print(open(file_path,'r',encoding='utf-8').read())

