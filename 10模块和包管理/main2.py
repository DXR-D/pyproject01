#导入的时候起别名，一般用于处理命名冲突，命名过长的情况
from shop import cat as tomcat
from shop.cat import work as work666
from goods import cat
from goods import demo_01_python_school as d_school
# 使用import导入模块起别名
import random as rd
tomcat.work()
work666()


#============导入的时候使用通配符*===============
#(不推荐此类语法，会降低代码的可读性）

from shop.cat import *
from goods import *
Cat('tom',999)
