word=input("enter word")
vowels="aeiou"
count=0
i=0
while i<len(word):
       if word[i].lower()not in vowels and word[i].isalpha():
           count+=1
       i+=1
print("number of consinants:",count)