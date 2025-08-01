#打开文件，打开的模式要用a或者w(如果文件不存在会自动创建文件
#todo:w模式会覆盖文件原有内容
# f = open(file='笔记1.txt',mode='w',encoding='utf-8')
# #写入文件
# f.write("fuck you")
# #关闭文件
# f.close()


#todo:a模式，不会覆盖，而是追加写入内容，会在文件内容结尾出进行写入
f = open(file='笔记1.txt',mode='a',encoding='utf-8')
f.write("我贼,bu66")
f.close()