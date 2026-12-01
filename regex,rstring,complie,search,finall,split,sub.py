#regex(regular expressions)#############################################################################################
#Regular expressions or powerful tools (module embedded in python is mainly used to find a pttern within a given string on statemenst
#or files and we mainly use it for text manipulation.
# a="codegnan is in vja"
# print(a)

# a="codegnan\nis\tin\nvja"
# print(a)

# #rstring################################################################################################################
# a=r"codegnan\nis\t\vija"
# print(a)

#compile(),search(),findall(),split(),sub()#############################################################################
#sequence characters##############################################################################################
# \w --> it matches alphanumeric characters (a-z, A-z, 0-9) and underscore (_)
# \W --> it matches non-aplhanumeric characters
# \d --> it matches digits(0-9)
# \D --> it matches non-digits
# \s --> it Represents whitespace characters(space, tab, newline)
# \S --> it Represents non-whitespace characters

# compile() : used for compiling a regex pattern into a regex object which can be used for matching using its match(), search() and other methods.
#import re

# a="mat map maths code cash cap mug dog donkey money"
'''b=re.compile(r"m\w")
print(b)

b=re.compile(r"m\w\w")
print(b)'''

# search(): used to search for a pattern in a string and returns the first occurence of the pattern if found, otherwise returns None
'''c=b.search(a)
print(c)'''

'''d=re.search(r"m\w+",a)
print(d)'''

# findall(): used to find all the occurences of a pattern in a string and return them as a list of strings. If no match is found, it returns an empty list.
'''e=re.findall(r"m\w+",a)
print(e)
print(*e)'''

# b=re.findall(r"m\w+",a)
# print(b)

'''b=re.compile(r"c\w+")
print(b)

b=re.search(r"c\w+",a)
print(b)

b=re.findall(r"c\w+",a)
print(b)'''

'''b=re.compile(r"d\w+")
print(b)

b=re.search(r"d\w+",a)
print(b)

b=re.findall(r"d\w+",a)
print(b)'''

# #split()
# x=re.split(r"m",a)
# print(x)

# y=re.split(r"\s",a)
# print(y)

# #sub()
# y=re.sub(r"maths","science",a)
# print(y)

#task

import re
sentence = "My pin is 4829 and my age is 21."
digits=re.findall(r"\d+", sentence)
print(*digits)
