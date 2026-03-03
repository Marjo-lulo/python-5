fo = []
pr = []
to = 0

while True:
    fod = input("Enter a food to buy (q to quit): ")
    if fod.lower() == "q":
        break
    else:
        pre = float(input(f"Enter the price of a {fod}: $"))
        fo.append(fod)
        pr.append(pre)
print("-----Your Cart-----")
for i in range(len(fo)):
    print(f"{fo[i]}: {pr[i]}$")
    to += pr[i]
print(f"The total price is {to}$")