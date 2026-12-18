'''for row in range(3):
    for col in range(5):
        print(col,end=' ')
    print()'''


'''for i in range(5):
    for j in range(5):
        print('*',end=' ')
    print()'''


#here i want to print 1 0 1 0 1
#                     0 1 0 1 0
#                     1 0 1 0 1
#                     0 1 0 1 0
#                     1 0 1 0 1

#to print this first find the index numbers of 1 and 0
# 1 = 00 02 04 11 13 20 22 24 31 33 40 42 44 sum of these numbers are even
# 0 = 01 03 10 12 14 21 23 30 32 34 41 43 sum of these numbers are odd



'''for row in range(5):
    for col in range(5):
        if (row+col)%2==0:
            print(1,end=' ')
        else:
            print(0,end=' ')
    print()'''



'''for row in range(5):
    for col in range(5):
        if col%2==0:
            print(0,end=' ')
        else:
            print(1,end=' ')
    print()'''
    
    
                  #or
                  
'''for row in range(5):
    for col in range(5):
        print(col%2,end=' ')
    print()'''


c=1
for row in range(5):
    for col in range(5):
        print(c,end=' ')
        c+=1
    print()



for row in range(5):
    for col in range(5):
        print(row * col,end=" ")
    print()

#   *
#   * *
#   * * *
#   * * * *
#   * * * * *
# here stars are in the relation of the 01 12 23 34 45 i.e., in 0th row there is 1 star, for 1st row there are 2 stars
'''
for row in range(5):
    for col in range(row+1):
        print('*',end=' ')
    print()'''


#    * * * * *
#    * * * *
#    * * *
#    * *
#    *
n=int(input("Enter the size:"))
for row in range(n):
    for col in range(n-row):
        print("*",end=' ')
    print()



