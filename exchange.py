Money=input("请输入带有符号的金额")
Value=eval(Money[0:-1])
if Money[-1] in ['￥']:
    D = Value/6
    print("美元金额为：{:.2f}$".format(D))
elif Money[-1] in ['$']:
    R = Value*6
    print("人民币金额为:{:.2f}￥".format(R))
else:
    print:("输入格式错误") 