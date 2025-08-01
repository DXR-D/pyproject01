"""
参数声明



"""
def user(name:str,age:int,sex:str):
    print("name:",name)
    print("age；", age)
    print("sex:", sex)
    return {"name":name,"age":age,"sex":sex}

res = user("乌萨奇","18","rabbit")
print("结果：",res)

#================实现计算两个数相加结果的函数=======
def add(a:int,b:int):
    return a+b
res = add(11,22)
print("结果：",res)


#===================同时返回多个（相加相减）结果========================
def add(a:int,b:int):
    return a+b,a-b
res = add(11,22)
print("结果：",res)
#============元组的简写语法===================
aa=11,22,33,44,55,66
bb="123",[11,2,3],{"aa":11}
print(aa)
print(bb)