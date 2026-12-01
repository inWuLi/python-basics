name, age ="李宇昊",24
print(f"{name}今年{age}岁，明年{age+1}岁")

nums = [3,1,4,1,5]
nums.append(9);nums.sort()
d={"apple":3,"pear":5}
s={1,2,2,3}     #字典无序且无重复元素，不可以用s[2]这种引用。
t={1,2}
print(nums[1:4],nums[-1],d["apple"],s,len(nums))

squares = [x*x for x in range(10) if x%2 == 0]
print(squares)

for i,v in enumerate(["a","b"]):
    print(i,v)
for x,y in zip([1,2],["a","b"]):
    print(x,y)

def stats(xs, scale=1.0,*extra,**kw):    #*name_! 是用来收集多余的普通参数的，如5，"ss"；**name_2是用来收集关键字参数的，如a=1"
    print(extra,"\n",kw)
    return min(xs)*scale,max(xs)*scale

lo,hi = stats([1,5,3],2.0)
print(lo,hi,stats([1,5],1,444,555,a=8,s=6))

class Dog:
    def __init__(self,name):    ##第一个参数自动传入创建的对象本身
        self.name = name

    def bark(self):
        return f"{self.name}:\"汪\""

print(Dog("旺财").bark())

try:
    with open("demo.txt","w",encoding="utf-8")as f:
        f.write("hello\nworld")
    with open("demo.txt",encoding="utf-8")as f:
        print(f.read().splitlines())
except FileNotFoundError:      #抛出报错，则执行except这块，except后面跟错误类型，如果抛出的错误类型等于except后面的错误类型则执行这段代码
    print("文件不存在")

    ##range是左闭右开

