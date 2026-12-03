#armstong or not
no=int(input("Enter a number :"))
ans1=no//100
ans2=no%100
ans3=ans2//10
ans4=ans2%10
res=(ans1*ans1*ans1)+(ans3*ans3*ans3)+(ans4*ans4*ans4)
if(no==res):
    print("It is armstrong")
else:
    print("Not amstrong")
