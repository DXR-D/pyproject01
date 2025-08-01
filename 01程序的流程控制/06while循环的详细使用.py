import time

i= 1
while i<=100:
    print(f'当前是执行的第{i}遍')
    i+=1
print("--------循环外面的代码-----")
#关于无限循环
while True:
    score = float(input("ss:"))
    if 0 <= score <= 45:
        grade = 'E'
    elif 45 < score < 60:
        grade = 'D'
    elif 60 <= score <= 75:
        grade = 'C'
    elif 85 <= score < 100:
        grade = 'B'
    elif 85 <= score < 100:
        grade = 'A'
    else:
        grade = '无效成绩'
        print("您输入的成绩有误")
        continue
        #开始新的循环
    print("您的考试成绩等级为:", grade)
    #-------是否要继续下一轮循环--------
    flag= input ("是否要继续?(y/n)")
    if flag == 'n':
        break
        #结束循环
    # print("无限循环")
    # #暂停一秒
    # time.sleep(1)