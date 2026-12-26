import sys

print(sys.version)
print(sys.argv)

print(sys.path)
print(sys.platform)

x=[12,23,34] #used memory size in bytes
print(sys.getsizeof(x))

print(sys.stdin.readline())  #read data from input

print(sys.stdout.write("Hello"))


age=15
if age<18:
    sys.exit("Not ELIGIBLE")
print("Eligibal")    

