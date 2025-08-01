class Phone:
    def call(self):
        print("打电话")

class Camera:
    def take_photo(self):
        print("拍照")

class GPS:
    def navigate(self):
        print("定位")

class Smartphone(Phone, Camera, GPS):
    def call(self):
        print("语音通话")
        super().call()#子类调用父类
# 实例化智能手机
my_phone = Smartphone()

# 使用智能手机的功能
my_phone.call()
my_phone.take_photo()
my_phone.navigate()