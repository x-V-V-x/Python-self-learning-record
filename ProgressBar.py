import time
scale = 50 

print("start".center(scale//2,'-'))
start = time.perf_counter()

for i in range(scale + 1):
    a = '*' * i
    b = '.' * (scale - i)
    c = (i / scale) * 100
    elapsed = time.perf_counter() - start
    print("\r{:^3.0f}%[{}->{}]{:.2f}s".format(c, a, b, elapsed), end = '', flush=True)
    time.sleep(0.05)
print("\n" + "end".center(scale//2,'-'))