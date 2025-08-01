class cat:
    #类属性（公有属性）
    leg = 4
    tail = 1
    aye = 2
    #类的私有属性
    __name = '菠萝头'
    def __init__(self,name,age,addr):
        print("self:",self)
        """初始化方法"""
        self.name = name
        self.age = age
        self.addr = addr
    def print_info(self):
        print("猫的名字：",self.name)
        print("猫的年龄：", self.age)
        print("猫的住址：", self.addr)





    #-------------------静态方法------------------------
#     @staticmethod
#     def get_addr():
#         """获取地址"""
#         return"开朗家中"
#     #---------------------类方法------------------------
#     #类方法第一个参数是cls
#     @classmethod
#     def print_info(cls):
#         print(f"这是一个{cls.__name}")
#         print(f"有{cls.leg}条腿")
#         print(f"有{cls.tail}条尾巴")
#         print(f"有{cls.aye}个眼睛")
#
#
#
#
#
#
#     #-------------------对象方法（实例方法）---------------
#     #第一个参数是self本身
#     def skill_01(self):
#
#        print("技能一:爬树")
#
#     def skill_02(self):
#         print("技能二：抓鱼")
#
#     def skill_03(self):
#          print("技能二：抓老鼠")
# #访问类属性
# print(cat.leg)
# #调用类方法
# cat.print_info()
# print(cat.get_addr())
#
# blt= cat()
# blt.name = '菠萝头'
# blt.age = 18
# blt.skill_02()

yumimao = cat('菠萝头',18,'开朗家中')
mashuxiaojuan = cat('麻薯小卷',18,'小卷家中')
print("玉米猫：",yumimao)
yumimao.print_info()
mashuxiaojuan.print_info()