#Local scope
'''def display():
    n=10
    print("inside:",n)
display()
print("Outside:",n) #here we will get an error as n is not defined because the n is declared with in the function locally'''



#Global scope
def display():
    print("inside:",n)
n=10
display()
print("Outside:",n)

#global keyword:the variable will have scope throughout the file
def display():
    global n
    n=10
    print("inside:",n)
display()
print("Outside:",n) #here we will not get any error even the n is defined with in the function bcoz of using global keyword

#note: we should not use global keyword for the variable which will be used as the parameter
#it will raise an error as name 'n' is parameter and global



#nonlocal keyword: this keyword is used whenever the variable should have a scope to the outside func but not to the complete file
def display():
    course="JFS"
    print("starting:",course)
    def update():
        nonlocal course
        course="PFS"
        print("updated:",course)
    update()
    print("final:",course)

display()

#built-in functions scope
#if we use built-in func as a variable then it will start working as a variable and lose its functionality
s="codegnan"
len=10
print(len(s)) #here it will raise an error telling 'int' object is not callable