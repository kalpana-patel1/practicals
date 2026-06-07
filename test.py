
numbers=[
      [1,2,3],
      [4,5,6],
      [7,8,9]
]
total=0
for i in numbers:

     for j in i:
           total+=j
print(f"sum of all elemnets is {total}")
######################question 2
students=[
      ["rahul",80,75,90],
      ["priya",85,80,85],
      ["rohit",75,70,80]
]
total_marks=0
for student in students:
      marks=student[1:]
      total_marks=sum(marks)
      print(f" {total_marks}")
     ################################ #question 3
employees={
      "rahul":90000,
      "priya":75000,
      "rohit":50000,
      "neha":80000
}
for emp in employees:
      if employees[emp]>60000:
            print(f"{emp} has a salary greater than 60000")
            ###############3question 4
def count_vowels():
      vowels="feuifhefbeuigfeh"
      count=0
      for i in vowels:
            if i in "aeiouAEIOU":
                  count+=1
      print(f"number of vowels in the string is {count}")
count_vowels()
#############question5
try:
      num1=int(input("enter the first number"))
      num2=int(input("Enter the second number"))
      ans=num1/num2
      print(ans)
except ZeroDivisionError as e:
      print("denominator cannot be zero")
############3question6
#count number of lines in afile 
data=open("file.txt","r")
f1=data.readlines()
count=len(f1)
print(f" number of lines in file.txt is {count}")
     


#copy contents from student.txt to backup.txt
with open("student.txt","r") as st:
      d1=st.read()
with  open("backup.txt","w") as b1:
      b1.write(d1)
print("successfully written data")



