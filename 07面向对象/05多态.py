class Animal(object):
    """动物类"""
    def speak(self):
        print('动物发出了声音')

class Cat(Animal):
    """猫类"""
    def speak(self):
        print('喵 喵 喵')

class Dog(Animal):
    """狗类"""
    def speak(self):
        print('汪 汪 汪')

class Hero:
    def speak(self):
        print('德玛西亚, 这个是英雄类的方法, 不是动物类的对象')

def work01(Ani: Animal):
    Ani.speak()

# 测试不同的对象
work01(Animal())
work01(Cat())
work01(Dog())
work01(Hero())#鸭子类型