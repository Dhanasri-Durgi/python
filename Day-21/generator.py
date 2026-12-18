#Generator is a special kind of iterator that created using a function which produces only one part as a output instead of loading memory with the all output by preserving the functions state
#here we will use yield keyword
#when we call again the same func then the next part of output is loaded into the memnory by deallocating the before part

'''def reels():
    res=('1-100','101-200','201-300','301-400','401-500','501-600','601-700')
    yield res[0]
    yield res[1]
    yield res[2]
    yield res[3]
    yield res[4]
    yield res[5]
    yield res[6]
feed=reels()
print(feed)  #here yield keyword is a lazy loader so to generate the valueswe need to use next()
print(next(feed))
print(next(feed))
print(next(feed))
print(next(feed))
print(next(feed))

print(next(feed))
print(next(feed))

#optimized code

def reels():
    res=('1-100','101-200','201-300','301-400','401-500','501-600','601-700')
    for i in res:
        yield i
    
feed=reels()
for i in feed: #generetor is integrated with for loop so we can use it
    print(i)
'''


#factors of a number using generator
'''def factors(n):
    for i in range(1,n+1):
        if n%i==0:
            yield i

p=factors(17)
for i in p:
    print(i)
'''
#print prime numbers from 1 to n
'''def prime(n):
    c=0
    for i in range(2,n+1):
        for j in range(2,i//2+1):
            if i%j==0:
                break
        else:
            yield i
        

res=prime(17)
for i in res:
    print(i)'''

#print fibonacci series
'''def fibo(n):
    a,b=0,1
    if n==1:
        yield 0
    elif n==2:
        yield 0
        yield 1
    else:
        yield 0
        yield 1
        for i in range(2,n):
            
            c=a+b
            a=b
            b=c
            yield c
res=fibo(10)
for i in res:
    print(i)'''


'''n=int(input())
def prime():
    for i in range(2,n+1):
        for j in range(2,i//2+1):
            if i%j==0:
                break
        else:
            yield i
res=prime()
for i in res:
    print(i)
'''

#frequency of words
n=input()
l=n.lower()
p=l.split()
d={}
for i in p:
    if i in  d:
        d[i]+=1
    else:
        d[i]=1
max=0
for i in d:
    if d[i]>max:
        max=d[i]
        max_word=i

print(max_word)


