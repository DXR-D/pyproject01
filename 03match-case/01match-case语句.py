# 解释：
# match <表达式>：match关键字后面跟一个表达式，结果用于模式匹配。
# case <模式>：case关键字后面跟一个模式，Python尝试与该模式进行匹配。
# 语句块：如果匹配成功，则执行对应的语句块。
# case _: 下划线 _ 代表匹配所有情况，即默认情况（类似于else语句）。

command =input ("请输入你的操作：")
match command:
    case "start":  # 如果命令是"start"
        print("开始执行啦")  # 打印"开始执行啦"
    case "stop":   # 如果命令是"stop"
        print("暂停执行啦")  # 打印"暂停执行啦"
    case "restart":  # 如果命令是"restart"
        print("重置")  # 打印"重置"
    case _:  # 如果命令不匹配上述任何情况
        print("没有匹配到输入的命令")  # 打印"没有匹配到输入的命令"