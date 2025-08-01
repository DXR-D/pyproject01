import os

path  = r'D:\pythoncode\pyproject01\08文件和路径操作'
#获取指定目录下面所有的文件和文件夹
res = os.listdir(path)
print(res)

for i in res:
    #拼接完整的路径
    file_path = os.path.join(path,i)
    print(file_path)
    #判断是否是文件
    if os.path.isfile(file_path):
        print("[文件]:",file_path)

    else:
        print("文件夹：",file_path)


