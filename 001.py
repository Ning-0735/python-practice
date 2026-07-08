total=0
for i in range(1,5):
    for j in range(1,5):
        for l in range(1,5):
            if ((i!=j)and(j!=l)and(l!=i)):
                print(i,j,l)
                total+=1
print (total)