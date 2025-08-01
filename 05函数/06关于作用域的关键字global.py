"""
global的作用
"""
a = 100

def work():
    global b
    b = 100
work()
print(b)