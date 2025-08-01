score = float(input("请输入您的成绩："))  # 将 fLoat 改为 float
# 判断成绩是否及格
match score:

    case n if n < 60:
        print("D")
    case n if n < 70:
        print("c")
    case n if n <85:
        print("b")
    case n if n <100:
        print("B")
    case _:
        print("您的考试无效")
