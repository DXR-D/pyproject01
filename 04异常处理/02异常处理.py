info = {"name1":"张三","age":18}
#捕获有可能会出现的异常情况
try:
    print(info["name"])
except KeyError as e:
    print('代码出错',e)
    print(info["name1"])