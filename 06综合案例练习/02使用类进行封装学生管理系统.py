""""
静态方法:方法里面没有使用类的属性和方法，也使用对象的其他属性和方法
类方法：方法里面会使用到类属性或类的方法，但是不会调用其他的对象属性和方法
对象方法（实例方法）：使用了对象的属性或其他的方法
todo:如果分不清该定义什么方法，全部定义成对象方法

"""








class StudentManager:
    student_list = [
        {'id': '1', 'name': '张三', 'math_score': '85', 'chinese_score': '90', 'english_score': '88'},
        {'id': '2', 'name': '李四', 'math_score': '78', 'chinese_score': '82', 'english_score': '80'}
    ]

    def main(self):
        """程序的入口函数"""
        print("==========欢迎使用成绩管理系统1.0版================！")
        while True:
            self.print_menu()
            n=input("输入您要选择的功能")
            match n:
                case '1':
                    self.add_student()
                case '2':
                    self.del_student()
                case '3':
                    self.search_student()
                case '4':
                    self.show_all_student()
                case 'q':
                    print("退出程序，欢迎下次使用")
                    return
                case _:
                    print("输入有误，请重新输入")

    @staticmethod
    def print_menu():
        print("========请按菜单提示选择功能=======")
        print ("【1】:添加学生")
        print ("【2】:删除学生")
        print("【3】 :查询学生信息")
        print ("【3】 :查询学生信息")
        print ("【2】:删除学生")

    @classmethod
    def add_student(cls):
        info = {
            "id": input("请输入学号:"),
            "name": input("请输入学生姓名:"),
            'math_score': input("请输入数学成绩: "),
            "chinese_score": input("请输入语文成绩: "),
            "english_score": input("请输入英语成绩: ")
        }
        cls.student_list.append(info)
        print('添加成功')

    @classmethod

    def del_student(cls):
        id = input("输入您要删除的学生的学号:")
        for stu in cls.student_list:
            if stu['id'] == id:
                print("您要删除的学生信息如下：", stu)
                cls.student_list.remove(stu)
                break
        else:
            print("您输入的学号不存在，请重新输入")

    @classmethod
    def search_student(cls):
        name = input("请输入您要查询的学生的名字：")
        found = False
        for stu in cls.student_list:
            if stu['name'] == name:
                print("您要查询的学生信息如下：", stu)
                found = True
                break
        if not found:
            print("未找到该名字的学生，请重新输入")

    @classmethod
    def show_all_student(cls):
        print("学生信息如下:")
        for item in cls.student_list:
            print(item)

# 创建StudentManager的实例并运行
manager = StudentManager()
manager.main()