from itertools import permutations

nums = input().split()
for i in permutations(sorted(nums)):
    print(" ".join(i))
