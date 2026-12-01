class BankAccount:
    def __init__(self, owner="", money=0):  #init里的属性属于对象，外面的属性是整个类共享
        self.owner = owner
        self.money = money

    def deposit(self, num):
        if num <= 0:
            raise ValueError(f"存款金额必须为正数，收到 {num}")
        self.money += num
        print(f"成功存款{num}元！当前余额为：{self.money}元")

    def withdraw(self, num):
        if num <= 0:
            raise ValueError(f"取款金额必须为正数，收到 {num}")
        if num > self.money:
            raise ValueError(f"余额不足：当前 {self.money}元，尝试取 {num}元")
        self.money -= num
        print(f"成功取款{num}元！当前余额为：{self.money}元")

    def balance(self):
        return self.money    #用return返回值，而不是打印。对象负责维护状态，打印交给调用方。


a = BankAccount("张三", 0)
try:
    a.deposit(100)
    a.withdraw(50)
    a.withdraw(999)
except ValueError as e:     ##raise Error("xxx")可以带上具体错误信息，调用时as x ， print(x)
    print(f"操作失败：{e}")
print("最终余额：", a.balance())