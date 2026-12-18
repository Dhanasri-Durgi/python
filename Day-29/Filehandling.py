'''file = open("sample.txt")  #this will open the file 

#the first line can also be written as file = open("sample.txt", "r")  #this will open the file in read mode

#read mode
print(file.read())  #this will read the file content
file.seek(0)  #this will move the cursor to the beginning of the file because after reading the file the cursor will be at the end of the file so we need to move it to the beginning of the file to read it again
print(file.read(10))  #this will read the first 10 characters of the file
file.seek(0)
print(file.readline())  #this will read the first line of the file
file.seek(0)
print(file.readlines())  #this will read all the lines of the file as a list

file.close()  #this will close the file'''



#recommended way to read a file
with open("sample.txt", "r") as file:  #this will open the file and automatically close it after the block is executed
    print(file.read())  
    file.seek(0)
    print(file.readline())
    file.seek(0)
    print(file.readlines())

#append mode
with open("sample.txt", "a") as file:  #this will open the file in append mode
    file.write("\nThis is a new line")  #this will add a new line at the end of the file
    #if we don't have that file then it will create a new file and add the content to it.
    #if we don't write the "\n" then it will add the new line at the end of the last line of the file.

#write mode
with open("sample.txt", "w") as file:  #this will open the file in write mode
    file.write("This is a new content")  #this will overwrite the existing content of the file
    #if we don't have that file then it will create a new file and add the content to it.

#performing more than one operation on a file
with open("sample.txt", "r+") as file:  #this will open the file in read and write mode
    print(file.read())  #this will read the file content
    file.write("\nThis is a new line")  #this will add a new line at the end of the file

with open("sample.txt", "w+") as file:  #this will open the file in write and read mode
    file.write("This is a new content")  #this will overwrite the existing content of the file
    file.seek(0)  #this will move the cursor to the beginning of the file
    print(file.read())  #this will read the file content

with open("sample.txt", "a+") as file:  #this will open the file in append and read mode
    file.write("\nThis is a new line")  #this will add a new line at the end of the file
    file.seek(0)  #this will move the cursor to the beginning of the file
    print(file.read())  #this will read the file content