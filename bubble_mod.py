import random
import time

random.seed(42)
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random": BASE,
    "B_sorted": sorted(BASE),
    "C_reverse": sorted(BASE, reverse=True),
    "D_nearly": None,
    "E_dups": [random.randint(0, 49) for _ in range(5000)],
}

D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i+1] = D[i+1], D[i]
DATA["D_nearly"] = D


def bubble_flag(a):
    arr = a.copy()
    n = len(arr)
    cmp_count = 0
    swap_count = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            cmp_count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1
                swapped = True
        if not swapped:
            break
    return arr, cmp_count, swap_count


def bubble_border(a):
    arr = a.copy()
    n = len(arr)
    cmp_count = 0
    swap_count = 0
    border = n - 1
    while border > 0:
        last = 0
        for j in range(border):
            cmp_count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1
                last = j
        border = last
    return arr, cmp_count, swap_count


for name, data in DATA.items():
    for fname, f in [("flag", bubble_flag), ("border", bubble_border)]:
        start = time.time()
        res, c, s = f(data)
        t = time.time() - start
        print(name, fname, c, s, round(t, 3), res == sorted(data))
