"""file = open("rohit.txt","r")
contents=file.read()
print(contents)
file.close()

file = open("rohit.txt","r")
contents=file.readline() # read only first line
print(contents)
file.close()


file = open("rohit.txt","r")
contents=file.readlines()# data deta to h pr list k form me
print(contents)
file.close()
file=open("rohit2.txt","w")# ye overwrite kr deta h ye naam k upper naam like deta h
file.write("hello world, keys ho")
file.close()

file = open("rohit2.txt","a")# ye jodta h pr last me
file.write("\nhello world, keys ho")
file.close()


#close a file
#close file with statement
with open("rohit2.txt","r") as file:
    contents = file.read()
    print(contents)
with open("rohit2.txt","r") as file:
    contents = file.readline()
    print(contents)
    """
import csv
with open("rohit2.txt","r") as file:
    contents = file.read()