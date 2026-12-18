#print 1 to 10 numbers using recursion
'''def display(n):
    if n>10:
        return
    print(n)
    display(n+1)
display(1)'''


#print numbers from 10 to 1
'''def display(n):
    if n>10:
        return
    display(n+1)
    print(n)
display(1)'''

#to print each letter from the given word
'''def string(n):
    if n==len(s):
        print()
        return
    print(s[n],end=' ')
    string(n+1)
    print(s[n],end=' ')
s="python programming"
string(0)'''

#to print the given word in the given format
#c
#co
#cod
#code
#codeg
#codegn
#codegna
#codegnan
'''def display(n):
    if n>len(s):
        print()
        return
    print(s[0:n])
    display(n+1)
s="codegnan"
display(0)'''


#here they will give ask u to print set of words with 3 letters then
#cod
#ode
#deg
#egn
#gna
#nan
'''def display(s,e):
    if s>len(n)-e:
        return
    print(n[s:s+e])
    display(s+1,e)
n="codegnan"
display(0,4)'''

#sum of n numbers
'''def display(n):
    if n<1:
        return 0
    return n+display(n-1)
print(display(10))'''


#factorial of a number
'''def factorial(n):
    if n<1:
        return 1
    return n*factorial(n-1)
print(factorial(5))'''

#sum of elements in the list
def sum_of_list(n):
    if n==len(l):
        return 0
    return l[n]+sum_of_list(n+1)
l=[1,2,3,4,5,6,7,8,9,10]
print(sum_of_list(0))

    




