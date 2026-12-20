# list are mutable
marks = [45,75,39,95]
student = ["Harsh","Darshan",9.60,5747]
print(student)
print(student[1:3])
print("orignal list : ",marks)
marks[3] = 100
print("After Update list :",marks)

#list methods:

l1= [23,56,100,5,8,2]
l1.sort()
print(l1)
l1.reverse()
print(l1)
student.append("skills")
print(student)
l1.insert(1,200)
print(l1)
ans =l1.pop()
print(ans)
l1.clear()
print(l1)