#                *
#              * *
#            * * *
#          * * * *
#        * * * * *

#here in code we need to use another loop for spaces


'''n=int(input("Enter the size:"))
for row in range(n):
    for space in range(n-row-1):
        print(" ",end=' ')
    for col in range(row+1):
        print("*",end=' ')
    print()'''


#    * * * * *
#      * * * *
#        * * *
#          * *
#            *

'''n=int(input("Enter the size:"))
for row in range(n):
    for space in range(row):
        print(" ",end=' ')
    for col in range(n-row):
        print("*",end=' ')
    print()'''

#  *
#  * *
#  * * *
#  * * * *
#  * * * * *
#  * * * *
#  * * *
#  * * 
#  *


'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    if row<=m:
        for col in range(row+1):
            print('*',end=' ')
    else:
        for col in range(n-row):
            print('*',end=' ')
    print()'''


#Alternative program for above problem

'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    if row<=m:
        print("* "*(row+1))
    else:
        print("* "*(n-row))'''


# Optimized solution for above problem

'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    print("* "*(row+1) if row<=m else "* "*(n-row))'''

#  * * * * * *
#  *         *
#  *         *
#  *         *
#  *         *
#  * * * * * *

'''n=int(input("Enter the size:"))
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or col==0 or col==n-1:
            print("*",end=' ')
        else:
            print(" ",end=' ')

    print()'''


# * * * * * * *
# *     *     *
# *     *     *
# * * * * * * *
# *     *     *
# *     *     *
# * * * * * * *



'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or row==m or col==0 or col==m or col==n-1:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print()'''

# * * * * * * *
# * *       * *
# *   *   *   *
# *     *     *
# *   *   *   *
# * *       * *
# * * * * * * *


'''n= int(input("Enter the size:"))
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or col==0 or col==n-1 or row==col or row+col==n-1:
            print("*",end=' ')
        else:
            print(" ",end=" ")

    print()'''


#Alphabet A
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or col==0 or col==n-1 or row==m:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''

#Alphabet B

'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or col==0 or col==n-1 or row==m:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''




#Alphabet C
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or col==0 :
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet D
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or col==0 or col==n-1 :
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''




#Alphabet E
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or col==0 or row==m :
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet F
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or  col==0 or row==m :
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet G
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or col==0 or (col==n-1 and row>=m) or (row==m and col>=m):
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''

#Alphabet H
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if  col==0 or col==n-1 or row==m:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''

#Alphabet I
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if  row==0 or row==n-1 or col==m:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet J
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or (row==n-1 and col<=m) or col==m or (col==0 and row>=m) :
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''



#Alphabet L
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if col==0 or row==n-1:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''

#Alphabet M

'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if col==0 or col==n-1 or (row==col and row<=m) or (row+col==n-1 and row<=m):
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet N
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if col==0 or col==n-1 or row==col:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet O
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if (( row==0 or row==n-1) and (col not in (0,n-1))) or ((col==0 or col==n-1) and (row not in (0,n-1))) :
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()
'''

#Alphabet P
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if col==0 or row==0 or row==m or (col==n-1 and row<=m):
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet Q
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if (( row==0 or row==n-1) and (col not in (0,n-1))) or ((col==0 or col==n-1) and (row not in (0,n-1))) or ((row==col) and row>=m) :
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''

#Alphabet R
n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or col==0 or (col==n-1 and row<=m) or (row==col and row>=m) or (row==m):
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()


#Alphabet S
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if (col==0 and row<=m) or row==0 or row==m or (col==n-1 and row>=m) or row==n-1:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet T
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or col==m:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''



#Alphabet U
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==n-1 or col==0 or col==n-1:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet X
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==col or row+col==n-1:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''


#Alphabet Y
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if (row==col and row<=m) or (row+col==n-1 and row<=m) or (col==m and row>=m):
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''



#Alphabet Z
'''n=int(input("Enter the size:"))
m=n//2
for row in range(n):
    for col in range(n):
        if row==0 or row==n-1 or row+col==n-1:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()'''

