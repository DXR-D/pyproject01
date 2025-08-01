""""
静态方法:方法里面没有使用类的属性和方法，也使用对象的其他属性和方法
类方法：方法里面会使用到类属性或类的方法，但是不会调用其他的对象属性和方法
对象方法（实例方法）：使用了对象的属性或其他的方法
todo:如果分不清该定义什么方法，全部定义成对象方法

"""

""""
怎么实现持久化存储：
1、运行的时候从文件中读取数据

2、程序运行结束，把数据写入文件中

"""





import json
class StudentManager:

    def load_DATA(self):
        """从json文件中加载学生的数据信息"""
        try:
            with open('DATA.json','r',encoding='utf-8') as f:
                 self.student_list = json.load(f)
        except Exception as e:
            print("未找到数据存储的文件，已为您重置了数据")
            self.student_list = []
    def save_DATA(self):
        with open('DATA.json','w',encoding='utf-8') as f:
            json.dump(self.student_list,f,ensure_ascii=False)
    def main(self):
        self.load_DATA()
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

            self.save_DATA()
    def print_menu(self):
        print("========请按菜单提示选择功能=======")
        print ("【1】:添加学生")
        print ("【2】:删除学生")
        print("【3】 :查询学生信息")
        print ("【4】 :查询所有学生信息")
        print ("【2】:删除学生")


    def add_student(self):
        info = {
            "uid": input("请输入学号:"),
            "name": input("请输入学生姓名:"),
            'math_score': input("请输入数学成绩: "),
            "chinese_score": input("请输入语文成绩: "),
            "english_score": input("请输入英语成绩: ")
        }
        self.student_list.append(info)
        print('添加成功')



    def del_student(self):
        id = input("输入您要删除的学生的学号:")
        for stu in self.student_list:
            if stu['id'] == id:
                print("您要删除的学生信息如下：", stu)
                self.student_list.remove(stu)
                break
        else:
            print("您输入的学号不存在，请重新输入")


    def search_student(self):
        name = input("请输入您要查询的学生的名字：")
        found = False
        for stu in self.student_list:
            if stu['name'] == name:
                print("您要查询的学生信息如下：", stu)
                found = True
                break
        if not found:
            print("未找到该名字的学生，请重新输入")


    def show_all_student(self):
        print("学生信息如下:")
        for item in self.student_list:
            print(item)

# 创建StudentManager的实例并运行
manager = StudentManager()
manager.main()