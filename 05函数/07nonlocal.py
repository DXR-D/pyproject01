# 定义了一个外层函数 outer_function()，在函数内部初始化了一个局部变量 outer_var 并赋值为 0。
# 在 outer_function() 内部定义了一个内层函数 inner_function()。
# 在 inner_function() 中，使用 nonlocal 关键字声明 outer_var，这表明 inner_function() 将使用并可能修改 outer_function() 作用域中的 outer_var 变量。
# inner_function() 将 outer_var 的值增加 1 并打印出来。
# 调用 inner_function()，在调用结束后，outer_function() 再次打印 outer_var 的值。
# 最后，调用 outer_function() 来执行整个过程。
def outer_function():
    outer_var = 0

    def inner_function():
        nonlocal outer_var  # 声明使用外层函数的变量
        outer_var += 1
        print(outer_var)

    inner_function()
    print(outer_var)

outer_function()
# 当 outer_function() 被调用时，inner_function() 首先将 outer_var 的值从 0 增加到 1 并打印，然后 outer_function() 再次打印 outer_var 的值，此时也是 1。