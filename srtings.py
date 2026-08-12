"""name="rohit"
print(type(name))
print(name)
print(" \"name\" " )
print(" \"age\" " )
print(" \"name\" " ))
#formated String
name= "naveen"
age= 17
print("my name is %s and my age is  %d" %(name,age))
#str.format(method)
name= "tarsem"
age= 23
print("my name is {} and my age is  {}" .format(name,age))
# index
print("my name is {0} and my age is  {1}" .format(name,age))
print("my name is {1} and my age is  {0}" .format(name,age))
print("my name is {name} and my age is  {age}" .format(name="vishal",age="23"))
#f string
print(f"my name is {name} and my age is {age}")
print(f"my name is {name} and my age is {age+5}")"""
"""# escaps charctersprint(" \"name\" ")
print(" \'name\'")
print("hello\nworld")
print("hello\tworld")
#oprater in python
a = "hello"
b = "python"
print(a+b)
print(a*2)
if "h" not in  a:
    print(a)
else:
    print("yees")
print(r"hello\nworld")"""
#string indexing
name= "   rohit   "
"""print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
print(name[-1])
print(name[-2])
print(name[-3])
print(name[-4])
print(name[::-1])
print(name[-5])
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())
print(name.lstrip())
print(name.rstrip())
print(name.replace("rohit","naveen"))"""
word= ("vishal","kumar")
zword="rohit,mourya"
print(zword.split(","))

print(" ".join(word))
a="hello world"
print(a.find("world"))
print(a.rfind("world"))
a="rohit mourya is a good boy and he is 21"
print(a.count("o"))
a="rohit2006"
print(a.isalnum())
print(a.isalpha())
print(a.isdigit())
#slicing
name="rohit mourya"
print(name[0:8:2])