'''import sys   #sys is a builtin module

print(sys.argv) #this is used when we need to collect the arguments that are passed during the run time
print(sys.path)
print(sys.version) #this gives the current version

sys.exit()  #this is used to exit or stop the execution'''


'''import platform

print(platform.system())  #this function tells which os we are using
print(platform.release())  #tells about the os release like windows 10 or 11
print(platform.processor()) #tells about the processor'''


'''import math

print(math.pi)
print(math.e)   #here it gives euclidien value
print(math.sqrt(121))
print(math.pow(2,5))   #for sqrt and pow func the ans will be in float values
print(math.ceil(12.000001))
print(math.floor(12.0000001))
print(math.fabs(-120))  #here it performs same as abs() but it gives answer in a float value
print(math.factorial(5))
print(math.gcd(12,16))
print(math.log(2,2))
print(math.sin(30))
print(math.cos(30))
print(math.tan(30))
print(math.degrees(120))
print(math.radians(120))'''



'''import random

random.seed(1) #if we include this line we would get the same output for any no.of executions other wise the output will change for every execution
print(random.random()) #here it gives random value between 0 to 1
print(random.randint(1,10)) #here it gives random integer between 1 to 10
print(random.uniform(1,10)) #here it gives random float value between 1 to 10

l=["python",'c','c++','mysql','java','fastapi']
print(random.choice(l)) #it gives random value from the list
print(random.choices(l,k=3)) #here it gives 3 random values from the list and it can give duplicate values

random.shuffle(l) #here it shuffles the values in the list
print(l)'''



''''from collections import Counter,defaultdict,deque

s="python programming"
print(Counter(s))
d=defaultdict(int) #it initializes the dict with the default values according to the input datatype
for i in s:
    d[i]+=1
print(d)



d=deque()
d.append(10)
d.append(20)
d.appendleft(30)
d.extend([40,50,60])
d.pop()
d.popleft()
d.pop()
print(d)'''




from itertools import combinations,permutations

#abc = ab,bc,ca these are combinations
#abc = ab,ba,bc,cb,ca,ac these are permutations

s="abcd"

com=list(combinations(s,3)) #here 3 represents the length of the word that we want and it is a lazy loader
per=list(permutations(s,3))

print([''.join(i) for i in com]) #here we will get output in the form of tuple like ('a','b','c') but we want it as 'abc' so we used join()
print([''.join(i) for i in per])

print([''.join(i) for i in combinations(s,3)]) #alternative line or optimized code 