#定义一个全局的列表，用来存储学生的信息
student_list = [
  {'id': '1', 'name': '2', 'math_score': '3', 'chinese_score': '4', 'english_score': '5'},
  {'id': '2', 'name': '2', 'math_score': '3', 'chinese_score': '4', 'english_score': '5'}
]
def main():
    """程序的入口函数"""
    #显示欢迎信息
    print("==========欢迎使用成绩管理系统1.0版================！")
    while True:
      print_menu()
      #显示菜单
      #用户选择
      n= input("请选择您要使用的功能：")
      #执行相关功能
      match n:
          case '1':
              add_student()
          case '2':
              del_student()
          case '3':
              search_student()
          case '4':
              show_all_student()
          case 'q':
              print("退出程序，欢迎下次使用")
              return
          case _:
              print("输入有误，请重新输入")


def print_menu():
    print("========请按菜单提示选择功能=======")
    print("""
    【1】添加学生,
    【2】删除学生,
    【3】查询学生信息,
    【4】显示所有学生信息,
    【q】输入q退出！"""
          )


def add_student():
    info = {}
    info["id"]= input("请输入学号:")
    info["name"]= input("请输入学生姓名:")
    info['math_score'] = input("请输入数学成绩: ")
    info["chinese_score"] = input("请输入语文成绩: ")
    info["english_score"] = input("请输入英语成绩: ")
    student_list.append(info)
    print('添加成功')


def del_student():
   id = input("输入您要删除的学生的学号:")
   for stu in student_list:
       if stu['id']==id:
           print("您要删除的学生信息如下：",stu)
           student_list.remove(stu)
           break
   else:
       print("您输入的学号不存在，请重新输入")



def search_student():
    name = input("请输入您要查询的学生的名字：")
    found = False  # 添加一个标志来检查是否找到了学生
    for stu in student_list:
        if stu['name'] == name:
            print("您要查询的学生信息如下：", stu)
            found = True
            break
    if not found:
        print("未找到该名字的学生，请重新输入")

def show_all_student():
    print("学生信息如下:")
    for item in student_list:
      print(item)

main()