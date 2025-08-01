"""
模块和包导入的语法

from xxx import xxx
import xxx(一般用于模块导入，很少用于包导入



#模块导入python的内置模块
import keyword
import os
import random
import pathlib
#导入自定义的包(被导入的包要位置运行与入口文件的同级目录中）
import shop
#导入自定义的模块
import work
"""
import keyword
#下面这种方便
#使用模块中的方法
print (keyword.kwlist)
#从包里面导入模块
from shop import cat
#从模块中导入函数，类，变量
from work import name
#从包下面的模块中导入函数、类、变量
from shop.cat import Cat