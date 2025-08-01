from pathlib import Path
import json
path = Path('DATA.txt')


content = path.read_text(encoding='utf-8')

print(content,type(content))


#json.loads方法的作用：将字符串中的json转换为python的数据类型
res = json.loads(content)
print(res,type(res))