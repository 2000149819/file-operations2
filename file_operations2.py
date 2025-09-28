new_file = open("NewFile.txt", "x")
new_file.close()

import os
print("Checking if my file exists or not...")
if os.path.exists("file2.txt"):
    os.remove("file2.txt")
else:
    print("The file does not exist.")

my_file = open("file.txt", "w")
my_file.write("Hi, I am Penguin and I am 1 yr old.")
my_file.close()

os.rmdir("file_operations")
