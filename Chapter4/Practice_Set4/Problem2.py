#Write a program to accept marks of 6 students and display them in a sorted manner.
student_marks = []
s1 = int(input("Enter marks of Student1 : "))
student_marks.append(s1)
s2 = int(input("Enter marks of Student2 : "))
student_marks.append(s2)
s3 = int(input("Enter marks of Student3 : t"))
student_marks.append(s3)
s4 = int(input("Enter marks of Student4 : "))
student_marks.append(s4)
s5 = int(input("Enter marks of Student5 : "))
student_marks.append(s5)
s6 = int(input("Enter marks of Student6 : "))
student_marks.append(s6)

print(student_marks)
print(sorted(student_marks))