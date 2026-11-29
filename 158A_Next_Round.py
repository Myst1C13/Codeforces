n, k = map(int, input().split())

l1 = list(map(int, input().split()))

threshold = l1[k-1]

count = 0

for i in l1:
    if i >= threshold and i > 0:
        count += 1

print(count)