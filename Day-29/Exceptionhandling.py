#Exception handling is used to handle the run time errors so that the normal flow of the application can be maintained.

#z='x'+1
#it throws an type error because we are trying to add a string and an integer.

'''try:
    z='x'+1
except TypeError:
    print("we cannot add two different datatypes")
else:            #else block is executed when there is no exception in the try block.
    print(f'No errors and the value of z is {z}')
finally:         #finally block is always executed whether the exception is handled or not.
    print("End of the program")'''


#handling multiple exceptions
'''try:
    a=a+10  #a is not defined so it will throw a name error.
    l=[2,3,3,12,21]
    print(l[10])  #here in list l we havve only 5 elements so it will throw an index error.
    a=10/0        #here we are trying to divide a number by zero so it will throw a zero division error.
    k={1:1,2:2,3:3}
    print(k[5])   #here we are trying to access a key which is not present in the dictionary so it will throw a key error.
    c=int(input("Enter a number: ")) #here if we enter a string instead of a number it will throw a value error.
    z='x'+1
except NameError:
    print("Variable is not defined")
except IndexError:
    print("Index is out of range")
except ZeroDivisionError:
    print("Division by zero is not possible")
except KeyError:
    print("Key is not present in the dictionary")
except ValueError:
    print("Invalid input")
except TypeError:
    print("we cannot add two different datatypes")
else:
    print("No errors")
finally:
    print("End of the program")'''


#Optimized way to handle multiple exceptions is to use a single except block and specify the exception types as a tuple.
'''try:
    a=a+10  
    l=[2,3,3,12,21]
    print(l[10]) 
    a=10/0        
    k={1:1,2:2,3:3}
    print(k[5])   
    c=int(input("Enter a number: ")) 
    z='x'+1
except (NameError, IndexError, ZeroDivisionError, KeyError, ValueError, TypeError) as e:
    print(f"An error occurred: {e}")
else:
    print("No errors")
finally:
    print("End of the program")'''


#when u dont know the type of exception that may occur you can use a generic except block to handle all types of exceptions.
'''try:
    a=a+10  
    l=[2,3,3,12,21]
    print(l[10]) 
    a=10/0        
    k={1:1,2:2,3:3}
    print(k[5])   
    c=int(input("Enter a number: ")) 
    z='x'+1
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print("No errors")
finally:
    print("End of the program")'''


#raising exceptions is used to raise an exception when a certain condition is met.
try:
    a=int(input("Enter a number: "))  #let us assume we are entering amount of money and we dont want to allow negative numbers.
    if a<0:
        raise Exception("Negative numbers are not allowed") #so we are raising an exception when the user enters a negative number.
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print(f"The number is {a}")
finally:
    print("End of the program")