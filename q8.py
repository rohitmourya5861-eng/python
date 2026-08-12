n=int(input("enter the number : "))
i =1
is_perfect_square = False

while i * i<=n:
   if i*i==n:
      is_perfect_square= True
      break
   i+=1
if is_perfect_square:
 print("is purfect")
else:
 print("is not purfect")