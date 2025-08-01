# with open('笔记.txt','w',encoding='utf-8') as f:
#     f.write("hello")

with open('笔记2.txt', 'wb') as f:  # 修正了文件名和模式的引号，并添加了逗号
    content = '哈哈哈'.encode('utf-8')  # 将字符串编码为utf-8字节
    print("content:", content)  # 打印编码后的字节内容
    f.write(content)  # 将字节内容写入文件