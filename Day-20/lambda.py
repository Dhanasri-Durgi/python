#lambda func is a small and anonymous function which is written in a single line of code
#var= lambda args:expression
#lambda supports if-else and nested if but it does not support elif ladder
#lamda also supports looping conditions with the help of map()
#filter() is used when we dont need to update all the elements
#filter() is used when we are working with a condition
#reduce() is used to combine all the elements into a single unit




#sum of three numbers
'''sot=lambda a,b,c:a+b+c
print(sot(10,20,30))'''

#calculate GST
'''gst= lambda price:price+price*0.18
print(gst(1000))'''

#calculate avg of numbers in a list
'''avg=lambda l:sum(l)/len(l)
l=[99,98,97,96,95]
print(avg(l))'''

#check whether a number is even or odd
'''iseven=lambda n:"Even" if n%2==0 else "Odd"
print(iseven(40))
print(iseven(27))'''

#check whether a character is vowel or not
'''isvowel=lambda n:"Vowel" if n in "aeiouAEIOU" else "Consonant"
print(isvowel("a"))
print(isvowel("z"))'''



#example prgm for nested if
'''def check(data,pro):
    if pro in data:
        if data[pro]['stock']>0:
            return f'product price:{data[pro]['price']}'
        else:
            return "Product is out of stock"

    else:
        return "product is unavailable"'''


'''check=lambda data,pro:(f"product price:{data[pro]['price']}" if data[pro]['stock']>0 else "product is out of stock") if pro in data else "product is unavailable"
data={
    'apple':{'stock':10,'price':50},
    'mango':{'stock':20,'price':100},
    'banana':{'stock':70,'price':58},
    'sapota':{'stock':0,'price':35},
    'coconut':{'stock':30,'price':70}
}
print(check(data,'apple'))'''

#map() is used whenever i want to loop each and every element in a list,tuple,str,set,dict
#prgm to extract the domain from the mailid
'''def domain(d):
    for i in range(len(d)):
        d[i]=(d[i].split('@')[1]).split('.')[0]
    return d
d=['xyz@codegnan.com','abc@gmail.com','pqr@yahoo.com']
print(domain(d))'''


'''d=['xyz@codegnan.com','abc@gmail.com','pqr@yahoo.com']
domain=list(map(lambda i:(i.split('@')[1]).split('.')[0],d))
print(domain)'''


#prgm to add 10 to the each and every element in the list
'''def add(l):
    for i in range(len(l)):
        l[i]+=10
    return l

l=[9,2,4,3,5,6,7]
print(add(l))'''


'''l=[9,2,4,3,5,6,7]
sum=list(map(lambda i:i+10,l))
print(sum)'''

#converting the words into uppercase
'''def cu(l):
    for i in range(len(l)):
        l[i]=l[i].upper()
    return l
l=['dhana','sri','durgi']
print(cu(l))

l=['dhana','sri','durgi']
cu=list(map(lambda i:i.upper(),l))
print(cu)'''


#calculating GST for all the elements in the dict
'''def gst(d):
    for i in d:
        d[i]=d[i]+d[i]*0.18
    return d
d={'a':20,'b':30,'c':40}
print(gst(d))'''

'''d={'a':20,'b':30,'c':40}
gst=dict(map(lambda i:(i[0],i[1]+i[1]*0.18),d.items()))
print(gst)'''


#filter()
#find the even numbers from the list
'''l=[1,2,3,5,66,67,56,7,34]
even=list(filter(lambda i:i%2==0,l))
print(even)'''

#find the vowels from the list
'''l=['a','b','c','d','e','f','h']
vowel=list(filter(lambda i:i in "aeiouAEIOU",l))
print(vowel)'''


#reduce()
from functools import reduce

l=[1,2,3,4,5,6,7,8,9,10]
sum=reduce(lambda i,sum:sum+i,l)
product=reduce(lambda i,product:product*i,l)
max1=reduce(lambda i,max:max if max>i else i,l)#find max element
min1=reduce(lambda i,min: min if min<i else i,l)#find min element

print(sum)
print(product)
print(max1)
print(min1)