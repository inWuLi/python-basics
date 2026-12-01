import numpy as np

a = np.array([1,2,3,4,5])
b = a[1:4]
print(b)    #切片b是视图
a[2]=0      #改了a，b也跟着变
print(b)
b[0]=0      #改了b，a也跟着变
print(a)