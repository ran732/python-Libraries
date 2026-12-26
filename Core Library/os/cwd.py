import os 

print(os.getcwd()) # get current working directory


print(os.chdir("C:/Users/MANISH/Desktop/PYTHON_LIBRARIES")) # change dir
print(os.getcwd())


folder = "C:/Users/MANISH/Desktop/L/PYTHON A/QPython/Practice questions"
for file in os.listdir(folder):  # to see files or folder in a folder
    if file.endswith(".py"):
        print(file)

folder = "C:/Users/MANISH/Desktop"
for file in os.listdir(folder):
    if file:
        print(file) 
        
print(os.mkdir("eleven")) # create dir
print(os.getcwd())     

print(os.rmdir("eleven")) # delete dir
print(os.getcwd())    
        
        
        

