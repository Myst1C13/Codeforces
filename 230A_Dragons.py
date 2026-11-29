import sys
s , n = map(int, input().split())

dragons = []

for i in range(n):
    x , y = map(int, input().split())
    dragons.append((x,y))

dragons.sort()

for d, p in dragons:
    if s <= d:
        print("NO")
        sys.exit()

    else:
        s += p

print("YES")
    

    