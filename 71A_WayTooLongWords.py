n = int(input())

l1= []

for i in range(n):
    s = input()
    l1.append(s)

l2 = []
for j in l1:
    if len(j) > 10:
        f1 = j[0]
        l = j[-1]
        l2.append(f"{f1}{len(j)-2}{l}")

    else:
        l2.append(j)

for x in l2:
    print(x)





