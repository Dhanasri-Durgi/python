'''c=[1,0,3,0,0,0,4,0,0,5,0,0,30,8]
while 0 in c:
    c.remove(0)

print(c)'''


'''i=1
while i<=10:
    print(i,end=' ')
    i+=1'''


'''i=10
while i>0:
    print(i,end=' ')
    i-=1'''


'''i=1
while i<=100:
    if i%2==0:
        print(i,end="   ")
    i+=1'''


#multiples of 5
'''i=5
while i<=100:
    print(i,end=' ')
    i+=5'''

#iterating a string
'''c="python programming"
i=0
while i<len(c):
    print(i,c[i])
    i+=1'''


#iterating a list
'''c=['a','b','c','d','e','f']
i=0
while i<len(c):
    print(i,c[i])
    i+=1'''


#iterating a tuple
'''c=('a','b','c','d','e','f')
i=0
while i<len(c):
    print(i,c[i])
    i+=1'''

#iterating set and dict is not possible with while loop bcoz in set and dict there is no indexing part



#usage of break
'''a=[1,2,3,4,5,6,7,8,9]
i=0
while i<len(a):
    if a[i]==5:
        break
    print(i,a[i])
    i+=1'''


#usage of continue
'''a=[1,2,3,4,5,6,7,8,9]
i=-1
while i<len(a)-1:
    i+=1
    if a[i]==5:
        continue
    print(i,a[i])'''



#here task is to pair the first and last letters of the word and the process continues
c='pythonprogramming'
i=0
j=len(c)-1
while i<=j:
    if i==j:
        print(c[i])
    else:
        print(c[i],c[j])
    i+=1
    j-=1




    