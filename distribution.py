import numpy as np
import matplotlib.pyplot as plt


fainal_result_tail = []
for y in range(10000):
    tails = [0]
    for x in range(10):
        coin = np.random.randint(0, 2)
        tails.append(tails[x] + coin)
    # print(tails)
    fainal_result_tail.append(tails[-1])
print(fainal_result_tail)

plt.hist(fainal_result_tail, bins=10)
plt.show()

        