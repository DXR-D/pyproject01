def work(a, b, c=88, d=100, *args, **kwargs):
    print('参数a:', a)
    print('参数b:', b)
    print('参数c:', c)
    print('参数d:', d)
    print('args:', args)
    print('kwargs:', kwargs)



# work(11,22)
# work(11,22,33,44)

# 1. 按位置传递参数值，如果多传的值会被保存到args中
# work(11,22,33,44,55, 66, 77, 88, 99, 100, 101, 102, 103 )

# 2. 按参数名传递参数值，如果多传的值会被保存到kwargs中
work(d=44, b=22, c=33, a=55, f=66, g=77, h=88, i=99, j=100, k=101)