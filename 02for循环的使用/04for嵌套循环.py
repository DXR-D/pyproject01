print ("""
*
* *
* * *
* * * *
* * * * *
* * * * * *
* * * * * * *
* * * * * * * *
* * * * * * * * *


""")
#通过for循环实现输出上面的图形
#外层控制行数
# for l in range (1,10):
#     #里面控制列数
#   for r in range(1, l):
#       print(f"*",end=' ')
#   print()



for l in range(1, 10):  # 外层循环控制行数
    for r in range(1, l):  # 里面的循环控制列数
        print(f"{r} * {l} = {r*l }", end=' ')
    print()

