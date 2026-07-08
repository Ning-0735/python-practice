year=int(input("请输入年份："))
month=int(input("请输入月份："))
day=int(input("请输入日期："))
def leapyear(year):
    if(year%4==0 and year%100!=0 or year%400==0):
        return True
    else:
        return False
days=0
months=[0,31,28,31,30,31,30,31,31,30,31,30,31]
for i in range(1,month):
    days+=months[i]
days+=day
if leapyear(year)and month>2:
    days+=1
print(days)
