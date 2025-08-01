#计数器循环打印从 1 到 10 的数字。
i = 1
while i <= 10:
    print(i)
    i += 1
#条件驱动循环根据特定条件执行操作，如用户输入数据直到符合要求。
# 示例：提示用户输入一个大于 10 的数字，如果不符合则继续提示。
number = int(input("请输入一个大于10的数字:"))
while number <= 10:
    number = int(input("数字太小，请重新输入:"))
print("输入正确!")
# 处理用户菜单：
#
# 使用 while 循环控制菜单选项的展示，直到用户选择退出。
# 示例：简单的文本菜单系统。
while True:
    print("1. 查看余额")
    print("2. 存款")
    print("3. 取款")
    print("4. 退出")
    choice = input("请选择操作: ")
    if choice == '4':
        break