
#print 1 to n numbers in the list
n=16
res={i: i for i in range(1,n+1)}
print(res)

#print factors for the given number
n=16
res1={i: i  for i in range(1,n+1) if n%i==0}
print(res1)