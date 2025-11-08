# create a new file
new_file = open("New_fie.txt", "x")
new_file.close()

# chek if a file exists
# os module allows programs to perform OS based tasks sich as rename, removing, creating and deleting files or direectories
import os 
print("Checking if my_file exists or not")
if os.path.exists("my_file.txt"):
     os.remove("my_file.txt")
else:
     print("The file does not exist")

# create a new if it doesn't
my_file = open("my_file.txt", "w")
my_file.write("hi! I am Penguin and i am of 1 ytr old")
my_file.close()

#deleting file named Codingal
os.remove("Codingal.txt")

# delete the folder
os.rmdir("Folder")