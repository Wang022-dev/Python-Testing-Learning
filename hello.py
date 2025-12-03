print("Hello HR")
name = "张三"
print(name)
age = 18
print(type(age))
type(age).print
#输入
input('提示信息')
# 变量 = input('提示信息')
 result = input('写入内容：')
 print(type(result),result)
 #类型转化
age = input('输入你的年龄：')
print('age本来的类型：',type(age))
age1 = int(age)
print('转换后age的类型：',type(age))
print('转换后age的类型：', type(age1))
#删除一行 ctrl+x
#复制粘贴一行CTRL D
#快速在代码下方新建一行shift+enter
#python-f字符串，
#1.需要在字符串前面加上f/F2.占位符统一变成{}3.需要填充的变量写在{}中
print(f'我的名字是{XX}，年龄是{xx},身高是{xx m}')