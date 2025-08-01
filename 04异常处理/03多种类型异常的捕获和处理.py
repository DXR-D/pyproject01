info = {"name1":"张三","age":18}
#多个except
try:
    print(sex)
    print(info["name"])
except KeyError as e:
    print('代码出错',e)
    print(info["name1"])
except NameError as e:
    print("出错：",e)