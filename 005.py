n=eval(input("请输入一个整数："))
#取绝对值
n=abs(n)
sum=0
while n>0:
    i=n%10
    n=n//10
    sum+=i
print(sum)