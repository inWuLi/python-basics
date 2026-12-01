import numpy as np
import time
P = np.random.randn(1000,2)

#循环版：
def dist_loop(P):
    n = len(P)
    D = np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            D[i,j] = np.sqrt((P[i,0] - P[j,0])**2 + (P[i,1] - P[j,1])**2)
    return D

#广播版：
def dist_broadcast(P):
    diff = P[: , None , :] - P[None , : , :]
    print(diff.shape)
    return np.sqrt((diff**2).sum(axis=2))


t0 = time.perf_counter()
D1=dist_loop(P)
t1 = time.perf_counter()

t2 = time.perf_counter()
D2=dist_broadcast(P)
t3 = time.perf_counter()

print(f"循环版 {t1-t0:.3f}s / 广播版 {t3-t2:.3f}s / 加速 {(t1-t0)/(t3-t2):.0f}x")
print("结果是否一致：",np.allclose(D1,D2))