"""def display():
      data=open("file.txt","r")
      print(data.read())
display()

def display1(x):
      data=open(x,"r")
      print(data.read())
display1("file.txt")

def display1(x):
      try:
            data=open(x,"r")
            print(data.read())
      except FileNotFoundError as e:
            print("filenot found",e)
display1("file1.txt")
f=open("file.txt","r")
d1=f.readline()
print(d1)
d2=f.readline()
print(d2)
d3=f.readlines()
print(d3)    

file_name=input("enter the file name:")
word=input("enter the word to search:")
f=open(file_name,"r")
data=f.readline()
if word in data:
      print(f"{word} is present in the file")
else:
      print(f"word{word} is not found in the file")
print(data)
"""
"""
file_name=input("enter the file name:")
word=input("enter the word to search:")
try:
      def file_open(x,y):
            f=open(x,"r")
            data=f.read()
            
      if word in file_name:
            print(f"{word} is present in the file")
      else:
            print(f"word{word} is not found in the file")
except FileNotFoundError as e:
      print("file not found",e)
file_open(file_name,word)
#############################
write(w)
append(a)
write text
if file is not present then it will  be created with w and a mode

my_data="this is a sample data to write in the file"
my_data1="this is a sample data to append in the file"
d=["\ngreen\n","yellow\n","red\n"]
f1=open("file.txt","w+")
f1.write(my_data)
f1.writelines(d)#writelines is used to write a list of strings to a file
print("data written to the file successfully")
f1.seek(0)
print(f1.read())
f1.close()"""
number=int(input("enter the number to print table:"))
with open("table.txt","w") as f:
    for i in range(1,11):
        f.write(f"{number} x {i}={number*i}\n")





