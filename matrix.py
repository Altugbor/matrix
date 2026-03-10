x=[[6,6],
   [6,6]]
y=[[6,6],
   [6,6]]
add=[[0,0],
     [0,0]]
for i in range(2):
    for j in range(2):
        add[i][j]=x[i][j]+y[i][j]
print(add)
difference=[[0,0],
            [0,0]]
for i in range(2):
    for j in range(2):
        difference[i][j]=x[i][j]-y[i][j]
print(difference)
produkt=[[0,0],
         [0,0]]
for i in range(2):
    for j in range(2):
        produkt[i][j]=x[i][j]*y[i][j]
print(produkt)