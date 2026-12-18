#Pass by value: refers to passing immutable elements such as int,float,str,tuple and bool.so the inside function will not effect the content outside of the function
#Pass by reference: refers to passing mutable elements such as list,set,dict so the inside fun will effect the content outside the function.

#for int
def display(n):
    n+=10
    print('Inside function:',n)

n=10
display(n)
print("Outside function:",n)

#for float
def display(n):
    n+=10.3
    print("Inside function:",n)

n=10.3
display(n)
print("Outside function:",n)

#for str
def display(n):
    n+="sri"
    print("Inside function:",n)

n="Dhana"
display(n)
print("Outside function:",n)

#for list
def display(n):
    n.append(5)
    print("Inside function:",n)

n=[1,2,3,4]
display(n)
print("Outside function:",n)

#for tuple
def display(n):
    n+=(5,6,7)
    print("Inside function:",n)

n=(1,2,3,4)
display(n)
print("Outside function:",n)

#for set
def display(n):
    n.update({5,6,7})
    print("Inside function:",n)

n={1,2,3,4}
display(n)
print("Outside function:",n)

#for dict
def display(n):
    n[5]=5
    print("Inside function:",n)

n={1:1,2:2,3:3,4:4}
display(n)
print("Outside function:",n)

#for bool
def display(n):
    n=False
    print("Inside function:",n)

n=True
display(n)
print("Outside function:",n)