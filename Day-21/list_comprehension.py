#In Python, a list comprehension is a concise syntax for creating a new list by applying an expression to each item in an iterable, optionally filtering items with a condition
#whenever u see list declaration,iteration and updation in those cases we can use list comprehension bcoz we can write the code in  a single line

#print numbers in a list from 1 to n
res=[]
n=16
for i in range(1,n+1):
    res.append(i)
print(res)

res=[i for i in range(1,n+1)]

#print factors of a given number
res1=[]
n=16
for i in range(1,n+1):
    if n%i==0:
        res1.append(i)

res1=[i for i in range(1,n+1) if n%i==0]
print(res1)

#print the words from the list which starts with d
n=['sowmya','swathi','dhanasri','srija']
res2=[]
for i in n:
    if i.startswith('d'):
        res2.append(i)

res2=[i for i in n if i.startswith('d') ]
print(res2)

#replace odd numbers with 0
n=[1,2,3,4,5,6,7,8,9,10]
res3=[]
for i in n:
    if i%2==0:
        res3.append(i)
    else:
        res3.append(0)

res3=[i if i%2==0 else 0 for i in n ]

print(res3)

