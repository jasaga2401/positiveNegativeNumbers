pnumber = 0
nnumber = 0
# setting up nlist
nlist = []

# entering numbers into nlist
for x in range(0, 4):
    nlist.append(  int(input("Enter a number: "))  )

for item in nlist:

    if (item > 0):
        pnumber += 1
    elif (item < 0):
        nnumber += 1
    else:
        print('Not a positive or negative number')

print("You had {} positive and {} negative numbers".format(pnumber, nnumber))

