from pathlib import Path

#目录创建（可以给定一个不存在的路径，可以递归创建）
# p = Path(r'D:\pythoncode\pyproject01\09路径的操作\python666\demo.txt\py\pathlib')
# p.mkdir(parents=True, exist_ok=True)

# p = Path(r'D:\pythoncode\pyproject01\09路径的操作\01绝对路径和相对路径.py')
# res = p.read_text(encoding='utf-8')
# print(res)

#写入文件内容
p = Path('.')/'demo2.txt'

p.write_text("你好",encoding='utf-8')



