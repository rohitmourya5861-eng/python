string=input("enter string")
char_to_count=input("enter char count")
cout=0
i=0
while i<len(string):
    if string[i]==char_to_count:
        cout+=1
    i+=1
print(cout)