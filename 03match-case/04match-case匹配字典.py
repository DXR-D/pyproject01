name = input("请输入名字:")
age = int(input("请输入年龄："))
#通过字典的键对值匹配
dic = {"name":name,"age":age}
match dic :
    case {"age":18}:
        print("年龄18",dic)
    case {"name":xiaoming} :
        print("名字小明",dic)