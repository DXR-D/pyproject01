import json
info ={
    "name": "张三",
    "age":"18",
    "address":"北京",
    "phone":"12334555"
}

print("info的类型:",type(info))

#将字典转换为json字符串

info_json = json.dumps(info,ensure_ascii=False)
print("json_info的数据类型:",type(info_json),info_json)

#将json字符串转换为字典或列表
s = '{"name": "张三", "age":"18", "address":"北京", "phone":"12334555"}'

res = json.loads(s)
print(type(res))