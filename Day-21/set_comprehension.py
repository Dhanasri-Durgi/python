#set comprehension also have the same functionalities as list comprehension


#print numbers in a set from 1 to n
res=set()
n=16
for i in range(1,n+1):
    res.add(i)
print(res)

res={i for i in range(1,n+1)}


#print the factors of a given number
res1=set()
n=16
for i in range(1,n+1):
    if n%i==0:
        res1.add(i)
print(res1)

res1={i for i in range(1,n+1) if n%i==0}
print(res1)
