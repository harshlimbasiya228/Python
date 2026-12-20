#three way to use string in python

str1 = 'Python Programming'
str2 = "nvfhur88"
str3 = """hello python"""

# String is inmutable in python = no change 

name = "python"
print(len(name))
print(name[0])
print(name[-1])

"""output is : 
6
p
n"""

# s1 = name[ind_start:ind_end]
# ind_start means first index includes and ind_end means last index is not includes

# s1[0:3] returns -> char from 0 to 3
# s1[1:3] returns -> char from 1 to 3

namesort = name[0:2] # result = py
print(namesort)

s1 = name[:3] #same as name[0:3]
print(s1)

String = "cbdgeyryv"
s2 = String[-4:-1] #yry #same as String[5:8]
print(s2) 
print(String[5:8]) #yry

# skip value index
num = "123456789"
print(num[1:7:2])