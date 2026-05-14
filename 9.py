from itertools import combinations

nums = input().split()
k = int(input())
for combo in combinations(nums, k):
    print(" ".join(combo))
