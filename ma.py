na = []
ph = []
num = 3

for i in range(num):
    ne = input("Name: ")
    phe = int(input("Phone Number: "))

    na.append(ne)
    ph.append(phe)

    print("\nName\t\t\tPhone Number\n")

    for i in range(num):
        print("{}\t\t\t{}".format(na[i],ph[i]))

    se = input("\nEnter search term: ")
    print("Search result:")

    if se in ne:
        index = ne.index(se)
        phe = ph[index]
        print("Name: {}, Phone Number: {}".format(se,phe))

    else:
        print("Name Not Found")