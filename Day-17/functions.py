#print numbers from 1 to 10
'''def numbers():
    for i in range(1,11):
        print(i,end=' ')
    print()
numbers()
numbers()
numbers()'''



#Checking prime number or not
'''def factors(n):
    c=0
    for i in range(1,n+1):
        if n%i==0:
            c+=1
    if c>2:
        print(f'{n} is not a prime number')
    else:
        print(f'{n} is a prime number')
factors(int(input("Enter number:")))'''

#Optimized code for prime numbers
'''def isprime(n):
    for i in range(2,n//2+1):   #here we started checking from 2 bcoz we know that 1 is factor for every thing and we stopped at n//2 bcoz for 12 there are no factors after 6 and for 15 there are no factors after 7

        if n%i==0:   #here if this condition satisfies then that number have more than 2 factors so it is not a prime number
            return "not a prime number"
    return "Prime number" 
print(isprime(int(input("Enter number:"))))'''



#sum of the digits of a given numbers
'''def sumofdigits(n):
    total=0
    while n>0:
        total+=n%10
        n//=10
    return total
print(sumofdigits(12345))'''

#Reverse of a number
'''def reverse(n):
    num=0
    sum=0
    while n>0:
        num=n%10  #here we get the remainder
        n//=10    #here we get the number with out the last digit for example 365 for 3657
        sum=(sum*10)+num    #here we are making multiply the reaminder with 10 and adding the remainder which comes in another loop
    return sum
print(reverse(12345))'''


#Positional arguments
'''def display(name,email,password):
    print("name:",name)
    print("Email:",email)
    print("Password:",password)
display("abc","abc@gmail.com","abc@123")
display("abc@gmail.com",'abc@123','abc')'''



#Keyword arguments
'''def display(name,email,password):
    print("name:",name)
    print("Email:",email)
    print("Password:",password)
display(name="abc",email="abc@gmail.com",password="abc@123")
display(email="abc@gmail.com",password='abc@123',name='abc')'''


#Default arguments
'''def display(name,email,password,phonenumber=None):
    print("name:",name)
    print("Email:",email)
    print("Password:",password)
    print("Phonenumber:",phonenumber)
display("abc","abc@gmail.com","abc@123")
display("abc","abc@123","abc@gmail.com",1234567890)'''


#Variable-length arguments for positonal arguments
'''def display(*n):
    print(n)
print(1,2,3,4,5)
print(1,2)
print(1,2,3,4)'''

#Variable-length arguments for keyword arguments
'''def display(**n):
    print(n)
display(n1=1,n2=2,n3=3)
display(n1=1,n2=2)'''

#print the highest and lowest marks from the dictionary
def highest(data):
    max=0
    res=''
    for i in data:
        if data[i]>marks:
            max=data[i]
            res=i
    print(f'Highest marks {res}:{max}')    

def lowest(data):
    min=9999999
    res=''
    for i in data:
        if data[i]<min:
            min=data[i]
            res=i
    print(f'Lowest marks {res}:{min}')    


data={}
n=int(input("Enter the no.of students:"))
for i in range(n):
    name=input("Enter the name:")
    marks=int(input("Enter the marks:"))
    data[name]=marks
highest(data)
lowest(data)
