class all_student:
    __name = '基础学生类'
    aa = 100
    def __init__(self,name,age,id):
        self.name = name
        self.age = age
        self.id = id

    def get_info(self):
        return f"学号：{self.id}, 名字:{self.name}, 年龄：{self.age}"



class student1(all_student):
    def __init__(self,name,age,id,grade,mobile):
     # self.name = name
     # self.age = age
     # self.id = id
     #直接调用父类里面实现的初始化方法对上面的三个属性进行初始化赋值
     super().__init__(name,age,id)
     self.grade = grade
     self.mobile = mobile
    def get_info(self):
        print (f"学号：{self.id}, 名字:{self.name}, 年龄：{self.age},班级：{self.grade},手机号:{self.mobile}")


class student2(all_student):
    def __init__(self):
      pass

xm = all_student("小明","18","03228001")

print(xm.aa)
print(xm.get_info())
xm = student1('小明',18,'01','高一','184555555454')
xm.get_info()