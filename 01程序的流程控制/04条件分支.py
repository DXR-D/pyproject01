#单分支
# score = float(input("ss:"))
# if score < 60:
#     print("您的考试不及格！")

#双分支
# score = float(input("ss:"))
# if score < 60:
#     print("您的考试不及格！")
# else:
#     print("您的考试及格！")


#多分支语句
score = float(input("ss:"))
if 0<= score <=45:
    grade = 'E'
elif 45 < score <60:
    grade = 'D'
elif 60<= score <=75:
    grade = 'C'
elif 85 <= score <100:
    grade = 'B'
elif 85 <= score <100:
    grade = 'A'
else:
    grade = '无效成绩'
    print("您输入的成绩有误")
print("您的考试成绩等级为:",grade)
