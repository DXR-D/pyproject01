x = int(input("请输入x的坐标值："))
y = int(input("请输入y的坐标值："))
match(x,y):
    case(0,0):
        print("您输入的坐标是坐标原点：",x,y)
    case(x,0):
        print("您输入的坐标是横坐标的点：",x,y)
    case(0,y):
        print(f"{y}")
    case(x,y):
        print(f"{x},{y}")