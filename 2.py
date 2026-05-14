n = int(input())
common = set(input().split())
for i in range(n - 1):
    common &= set(input().split())
print(len(common))
