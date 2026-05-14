from itertools import combinations

nums = input().split()
n = len(nums)
for i in range(n + 1):
    for combo in combinations(nums, i):
        print(" ".join(combo))
