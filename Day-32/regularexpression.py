#match functions checks for a match only at the beginning of the string i.e, it will checks for the starting of my text is matching with the pattern or not

'''import re

pattern = r'[a-z]'
text = "codegnan"

res = re.match(pattern, text)  
print("Match found" if res else "Match not found")  

print(res.start() if res else "No match found")  #this will print the starting index of the match i.e, 0
print(res.group() if res else "No match found") #this will print the matched string i.e, "c"'''


#search function checks for a match anywhere in the string and returns the 1st match 

'''import re
pattern = r'[0-9]'
text = "code6543gnan" 

res = re.search(pattern, text)  
print("Match found" if res else "Match not found")  

print(res.start() if res else "No match found")  #this will print the starting index of the match i.e, 4
print(res.group() if res else "No match found") #this will print the matched string i.e, 6'''

#fullmatch function checks for a match only if the whole string matches the pattern i.e, it will checks for the whole text is matching with the pattern or not
'''import re
pattern = r'[0-9]{14}'  #this will match any string that contains exactly 14 digits
text = "98765432100000" 

res = re.fullmatch(pattern, text)  
print(res.group() if res else "No match found")''' 

#findall function returns a list of all the matches in the string
'''import re
pattern = r'[0-9]'  #['7', '8', '9', '9', '9', '9', '9', '9', '3', '4', '5', '2', '3', '2', '3']
pattern1 = r'[0-9]{2}'  #['78', '99', '99', '99', '34', '52', '23']
pattern2 = r'[a-z]'  #['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n', 'd', 'h', 'a', 'n', 'a', 's', 'r', 'i', 'f', 'f', 'd', 'd']
text = "codegnan 78999999 dhanasri 3452 >$%3fffdd 23dfgg" 


res = re.findall(pattern, text) 
res1 = re.findall(pattern1, text) 
res2 = re.findall(pattern2, text) 

print(res)
print(res1)
print(res2)'''

#finditer function returns an iterator yielding match objects for all non-overlapping matches of the pattern in the string
'''import re

pattern = r'[0-9]{2}'  #this will match any string that contains exactly 2 digits
text = "codegnan 78999999 dhanasri 3452 >$%fffdd 323dfgg"

res = re.finditer(pattern, text)
for match in res:
    print(match.start(), match.group())  #this will print the starting index of the match and the matched string'''

#split function splits the string at each match of the pattern and returns a list of the resulting substrings
'''import re

pattern = r'[0-9]'  
text = "my7sql7689py7th9on56j9ava55&&j" #the given string will be split at each digit and the resulting substrings will be returned as a list

res = re.split(pattern, text)
print(res)  '''

#sub function replaces the matches of the pattern with a specified string and returns the modified string
'''import re

pattern = r'[0-9]'  
text = "my7sql7689py7th9on56j9ava55&&j" #the given string will be split at each digit and the resulting substrings will be returned as a list

res = re.sub(pattern,'*', text) #here the given string will be replaced with '*' at each digit
print(res)'''  


#meta characters
#'.' matches any character except a newline

'''import re
pattern = r'h.t' #this will match any string that contains 'h' followed by any character and then 't'
text = "hi hello hat hot hit happ hayy h.t h_t h-t h*t h&t h+t h=t h/t h?t h;t h:t"

res = re.findall(pattern, text)
print(res) '''


#'^' matches the start of the string
'''import re
pattern = r'^h' #this will match any string that starts with 'h'
text = "hi hello hat hot hit happ hayy h.t h_t h-t h*t h&t h+t h=t h/t h?t h;t h:t"

pattern1 = r'^[a-z]' #this will match any string that starts with a lowercase letter
text1 = "khi hello hat hot hit happ hayy h.t h_t h-t h*t h&t h+t h=t h/t h?t h;t h:t"

res = re.findall(pattern, text)
res1= re.findall(pattern1, text1)
print(res)  #output : ['h']
print(res1)  #output : ['k']'''


#'$' matches the end of the string
'''import re
pattern = r't$' #this will match any string that ends with 't'
text = "hi hello hat hot hit happ hayy h.t h_t h-t h*t h&t h+t h=t h/t h?t h;t h:t"

res = re.findall(pattern, text)
print(res)  #output : ['t']'''

#'*' matches 0 or more occurrences of the preceding character
import re
pattern = r'ab*' #this will match any string that contains 'a' followed by 0 or more occurrences of 'b'
text = "ab abbb a abbbbbb abbbbbbb abbbbbbbb abbbbbbbbb ac aca abd"
res = re.findall(pattern, text)
print(res)

#'+' matches 1 or more occurrences of the preceding character
'''import re
pattern = r'ab+' #this will match any string that contains 'a' followed by 1 or more occurrences of 'b'
text = "ab abbb a abbbbbb abbbbbbb abbbbbbbb abbbbbbbbb ac aca abd"
res = re.findall(pattern, text)
print(res)'''

#'?' matches 0 or 1 occurrence of the preceding character
'''import re
pattern = r'ab?' #this will match any string that contains 'a' followed by 0 or 1 occurrence of 'b'
text = "a ab abbb abbbbbbbbb abd ac aca abc adcb"
res = re.findall(pattern, text)
print(res)'''



#'|' matches either the preceding character or the following character
'''import re
pattern = r'0|1' #this will match any string that contains '0' or '1'
text = "1234 6567 12233 0998 1000 0000 1111 2222 3333 4444 5555 6666 7777 8888 9999"
res = re.findall(pattern, text)
print(res)'''
