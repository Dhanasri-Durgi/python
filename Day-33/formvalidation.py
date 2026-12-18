#name validation
'''import re

name = input("Enter your name:")
pattern = r'^[a-zA-z]{2,15}( [a-zA-Z]{2,15})+$' #here we are accepting first name and lastname with min of 2 char and max of 15 char with space in between and we can add any other words
res = re.fullmatch(pattern,name)

print("valid name" if res else "Invalid name") #if i give D Dhanasri then it shows invalid name
'''

#username validation

'''import re

name = input("Enter your username:")
pattern = r'^[a-z0-9\._]{1,}$' #here we are accepting small alphabets,numbers,_,. symbols with a length of min 1 char and max no limit

res = re.fullmatch(pattern,name)
print("valid name" if res else "Invalid name") '''


#email validation
'''import re

email = input("Enter your email:")
pattern = r'^[a-zA-Z0-9\._]+@[a-zA-Z0-9\._]+\.[a-zA-z]{2,}$' #. is a meta character so when ever using . represent it as \.
res = re.fullmatch(pattern,email)
print("valid email" if res else "Invalid email") 
'''

#phone number validation
#numbers might start with +91 or 0 and it is optional so write it as (?:\+91|0) here + is a meta character so write it as \+
#numbers might written as +91 8985649240 there is a space between +91 and phone number so use " ?"
#phone number should start with 6-9 digits and should contain remaining 9 digits i.e. [6-9]\d{9}
#(?:(?:\+91|0) ?)? That means the mobile number can start directly with a digit, or it can have +91 or 0 as a prefix.
#(?:) represents optional


import re

phn = input("Enter your phn number:")
pattern = r'^(?:(?:\+91|0) ?)?[6-9]\d{9}$' #. is a meta character so when ever using . represent it as \.
res = re.fullmatch(pattern,phn)
print("valid number" if res else "Invalid number")


#Password validation
#(?=.*[A-Z]) tells it should have atleast one capital letter
#(?=.*[a-z]) tells it should have atleast one small letter
#(?=.*\d) tells it should have atleast one number
#(?=.*[@!#\$_\.\*\+]) tells it should have atleast one special character
#[a-zA-z0-9!#\$_\.\*\+] tells it may contain any of them
#{8,} tells it should have atleast 8 chars
#(?=.*) tells that atleast one concept should present


'''import re

password = input("Enter your password:")
pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@!#$_.*+])[A-Za-z0-9@!#$_.*+]{8,}$'
 
res = re.fullmatch(pattern,password)
print("valid password" if res else "Invalid password")'''