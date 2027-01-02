nums=[9,9,9,9]
total = 0
for num in nums:
    total=(total*10)+num
gt=total+1
list1=[]
while gt > 0:
    list1+=[gt%10]
    gt=gt//10
ans=list1[::-1]
print(ans)
