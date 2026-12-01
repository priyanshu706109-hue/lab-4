import numpy as np

n = int(input())
a = np.array(list(map(int, input().split())))

print("Maximum:", np.max(a))
print("Minimum:", np.min(a))
print("Mean: {:.2f}".format(np.mean(a)))
print("Sliced Array:", a[1::2])
print("Updated Array:", a + 5)