'''pin = 1234
for i in range(5):
    epin = int(input("Enter the pin:"))
    if epin == pin:
        print("Login Successful")
        break
    else:
        print("invalid pin")
else:                #here else is used with for loop, it will execute when the loop is exhausted and not break
    print("Maximum attempts reached! Please try again after 30 seconds")'''




'''l=[2,4,6,7,24,90,24,45,34,56,40]
t=int(input("Enter the number to search:"))

for i in range(len(l)):
    if t==l[i]:
        print(f'{t} is found at the index {i}')
        break
else:
    print(f'{t} is not found')'''





#Enumerate function is used to get the index of the element in the list
#enumerate function returns a tuple of index and value of the element in the list

c='codegnan'
for i in enumerate(c):
    print(i)

c=['a','b','c','d','e']
for i in enumerate(c):
    print(i[0],i[1])


c=('a','b','c','d','e')
for i in enumerate(c):
    print(i)



c={'a','b','c','d','e'}
for i in enumerate(c):
    print(i)

#here enumerate function is even used with set and dictionary   , but the order of the elements in the set is not guaranteed, so the index of the elements may not be in order.



c={'k1':'a','k2':'b','k3':'c','k4':'d','k5':'e'}
for i in enumerate(c):
    print(i) #it displays the index and the key of the dictionary, but not the value of the key. To get the value of the key, we can use the key to access the value in the dictionary.
    print(i[0],i[1],c[i[1]]) #here i[0] is the index, i[1] is the key and c[i[1]] is the value of the key in the dictionary.
