from pathlib import Path

p = Path('D:\pythoncode\pyproject01\09路径的操作')
file_path = p/'01相对路径和绝对路径.py'
#判断文件路径是否存在
print(file_path.exists())
#获取文件的相关属性
#获取完整的文件名
print(file_path.name)
#获取文件名，不含后缀
print(file_path.stem)
#获取文件后缀
print(file_path.suffix)

#获取文件所在的目录
print(file_path.parent)

#获取目录下面的所有文件
for i in p.iterdir():
    print(i)

