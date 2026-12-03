t=int(input("Enter your mark :"))
e=int(input("Enter your mark :"))
m=int(input("Enter your mark :"))
s=int(input("Enter your mark :"))
h=int(input("Enter your mark :"))
tot=t+e+m+s+h
avg=tot/5
print("The total mark :",tot)
print("your percentage :",avg,"%")
if(avg<35):
    print("You FAILED")
else:
    print("You have PASSED")
