import numpy as np

a = np.array([1,2,3,4])
print(a,a.shape,a.dtype)
print(a*2)
print(a+a)

m = np.arange(12).reshape(3,4)
print(m)
print(m.shape)
print(m.sum(axis=0))
print(m.sum(axis=1))

print("\n\n\n")

m = np.arange(12).reshape(3, 4)
v = np.array([10, 20, 30, 40])
print(m,"\n\n",v,"\n\n",m + v,"\n\n")
c = np.array([[100],[200],[300]])
print(m,"\n\n",c,"\n\n",m + c,"\n\n")
print(c.shape)