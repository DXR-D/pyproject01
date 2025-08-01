pi = 3.14159

# 保留两位小数
formatted_pi = f'圆周率:{pi:.2f}'
res2 = '圆周率:{:.2f}'.format(pi)
print(formatted_pi, res2)

# 假设 text 和 number 已经被定义
text = 'Hello'
number = 42

# 左对齐
left_aligned = f'文本:{text:<10} 数字:{number}'
print(left_aligned)

# 右对齐
right_aligned = f'文本:{text:>10} 数字:{number}'
print(right_aligned)

# 居中对齐
center_aligned = f'文本:{text:^10} 数字:{number}'
print(center_aligned)
#格式化带百分比显示
ss = '{:.2%}'.format(0.6)
print (ss)
