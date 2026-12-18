#the output should  be the sum of first number and last number and continues
'''l=[12,9,3,4,5,10,2,4,5,2,4,5]
sum=0
i=0
j=len(l)-1
while i<=j:
    sum1=l[i]+l[j]
    print(sum1)
    i+=1
    j-=1'''





'''bill=0
while True:
    product = input("Enter the product name(STOP):")
    if product == "STOP":
            print(f'the total amount is:{bill}')
            break
    
    price = int(input("Enter the price:"))
    quantity = int(input("Enter the quantity:"))

    
    
    bill+=price*quantity'''




l={'Bread':35,'Milk':45,'Sugar':50,'Salt':35,'Paste':55,'Brush':27,'Biscuits':60,'Coffee':45,'Flour':47,'Soap':35}
i=0
print("Welcome to the store".center(50,'-'))
print("MENU CONTAINS:")
for i in l:
    print(i.ljust(10,' '),':',l[i])

print("PICK THE PRODUCTS:")
carts={}
bill=0
while True:
    pro=input("Enter the product(exit):")
    if pro=="exit":
           
            break
    qua=int(input("Enter the quantity:"))
    
    bill+=qua*l[pro]
    carts[pro]=qua
print("BILL".center(50,'-'))
print('product Name  Quantity   Price' )
for i in carts:
     print(i.ljust(12,' '),str(carts[i]).ljust(12,' '),l[i])

print(f'Total bill: {bill}')
print("Thanks for shopping")
      



       




