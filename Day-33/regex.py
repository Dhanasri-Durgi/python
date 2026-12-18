#[] is ued to match any single character in the set. For example, [abc] will match either 'a', 'b', or 'c'.

'''import  re
pattern = r'[abc]' 
pattern1 = r'[a-z]' 
pattern2 = r'[A-Z]' 
pattern3 = r'[a-zA-z0-9]'
text = "bcaa678009od5tre344qscAopjBBDF"
res = re.findall(pattern, text)  #output : ['b', 'c', 'a', 'a', 'o', 'd', 't', 'r', 'e', 'q', 's', 'c', 'A', 'o', 'p', 'j', 'B', 'B', 'D', 'F']
res1 = re.findall(pattern1, text) #output : ['b', 'c', 'a', 'a', 'o', 'd', 't', 'r', 'e', 'q', 's', 'c', 'o', 'p', 'j']
res2 = re.findall(pattern2, text) #output : ['A', 'B', 'B', 'D', 'F']
res3 = re.findall(pattern3, text) #output : ['b', 'c', 'a', 'a', '6', '7', '8', '0', '0', '9', 'o', 'd', '5', 't', 'r', 'e', '3', '4', '4', 'q', 's', 'c', 'A', 'o', 'p', 'j', 'B', 'B', 'D', 'F']
print(res)
print(res1)
print(res2)
print(res3)'''


#() is used to group the characters. For example, (abc) will match either 'a', 'b', or 'c'.
'''import re
pattern = r'(abc)'
text = 'bcaa768009od5treabc344qscAopabjBBDF'
res = re.findall(pattern, text)  #output : ['abc']
print(res)
'''
#{} is used to match a specific number of occurrences of the preceding character. For example, a{3} will match 'aaa'.
'''import re

pattern = r'\d{3}' #this will match any string that contains exactly 3 digits
text = "bcaa768009od5tre344qscAopabjBBDF"
res = re.findall(pattern, text)  #output : ['768', '009', '344']
print(res)'''

#\d matches any digit character. For example, \d will match '0', '1', '2', '3', '4', '5', '6', '7', '8', or '9'.
#\D matches any non-digit character. For example, \D will match any character that is not a digit even spaces.

'''import re

pattern = r'\D' 
text = "bcaa7 68009od5tre 344qscAopab jBBDF"
res = re.findall(pattern, text)  
print(res)'''

#\w matches any digits or characters other than spaces

'''import re

pattern = r'\w' 
text = "bcaa7 68009od5tre 344qscAopab jBBDF"
res = re.findall(pattern, text)  
print(res)'''

#\W matches only spaces
import re

pattern = r'\W' 
text = "bcaa7 68009od5tre 344qscAopab jBBDF"
res = re.findall(pattern, text)  
print(res)

#\s matches only spaces
#\S matches digits and characters other than spaces