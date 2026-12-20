s = "Python Programming Course"
print(s.find("Pro"))
print(s.find("Course"))
print(s.find("Python",4))

print(s.rfind("Python"))

str = "Hello my name is Python"
print(str.index("my",3,9))
print(str.rindex("thon",5))
print(str.count("o"))

collage = "   Darshan University   "
print("lstrip()",collage.lstrip())
print("rstrip()",collage.rstrip())
print("strip()",collage.strip())


Address = "Rajkot, Gujarat, India"
print(Address.replace(",","=>"))
print(Address.replace("Gujarat","devloper"))

enro = "3"
print(enro.zfill(4))

tach = ['Bewt' ,'se' ,'python' ,'dbms']
sub = "---".join(tach)
print(sub) #Bewt---se---python---dbms

s1 = "cbdhe,rhtuf,fkrth,tjfi"
s2 = s1.split(",")
print(s2) #['cbdhe', 'rhtuf', 'fkrth', 'tjfi']