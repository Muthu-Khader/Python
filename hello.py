print ("Hello Love!")

lst = []

for i in range(1,6):
    print(i)
    lst.append(i)

print(lst)

iter = 0

while (iter != len(lst)):
    if lst[iter] %2 == 0:
        print(f"{lst[iter]} is even")
    iter += 1

