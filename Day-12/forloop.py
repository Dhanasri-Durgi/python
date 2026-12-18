#for loop can be applied only on str,list,tuple,set,dict,range()

'''s='codegnan'
for i in s:
    print(i)'''



'''s=input("Enter the string:")
for i in s:
    if i in 'aeiouAEIOU':
        print(i)'''




'''s=[1,2,3,4,5,6,7,8,9]
for i in s:
    print(i)'''



'''s=list(map(int,input("Enter the numbers:").split()))
for i in s:
    if i%2==0:
        print(i)'''




'''s=tuple(map(int,input("Enter the numbers:").split()))
sumoftuple=0
for i in s:
    sumoftuple+=i

print(f"Sum of tuple is:{sumoftuple}")'''



'''s=set(map(int,input("Enter the numbers:").split()))
max=0
for i in s:
    if i>max:
        max=i
print(f"Maximum element in the set is:{max}")'''





'''s={'python':90,'mysql':47,'fastapi':89,'css':79}
for i in s:
    print(i,end='')     #to print the keys of the dictionary
    print(s[i]) #to print the values of the dictionary'''







'''s={'python':90,'mysql':47,'fastapi':89,'css':79}
sum=0
for i in s:
    sum+= s[i]
print(f"Sum of the values in the dictionary is:{sum}")'''




'''for i in range(1,11):
    print(f'{i}',end=' ')    #to print the numbers from 1 to 10

for i in range(20,0,-1):
    print(i,end=' ')          #to print the numbers from 20 to 1 in reverse order

for i in range(0,101,2):
    print(i,end=' ')          #to print the even numbers from 0 to 100'''




'''n=int(input("Enter the number:"))
for i in range(1,11):
    print(f'{n} * {i} = {n*i}')'''


#range function is used for only integer values, it will not work for float values and any other data types. It is used to generate a sequence of numbers. It can take one, two, or three arguments.

#given input as codegnan
#output should be c0o1d2e3g4n5a6n7
#for indexing we will  use range() for str,list and tuple

'''s='codegnan'
for i in range(0,len(s)):
    print(s[i],i,end=' ')'''

#input: 12,34,45,10,78,43,80
#output: 0+1+3+4+6=14 i.e, sum of the indexes of even numbers in the list

'''d=[12,34,45,10,78,43,80]
sum=0
for i in range(len(d)):
    if d[i]%2==0:
        sum+=i

print(sum)'''


#input: 12,34,45,10,78,43,80
#output: 2*5=10 i.e, product of the indexes of odd numbers in the list

d=(12,34,45,10,78,43,80)
product=1
for i in range(len(d)):
    if d[i]%2!=0:
        product*=i

print(product)
