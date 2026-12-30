def two_sum(nums,target):
    l,r = 0,len(nums)-1
    while l < r:
        s = nums[l] + nums[r]
        if target == s:
         return [l,r]
        elif s > target:
            r -=1
        elif s < target:
            l +=1
    return []
print(two_sum([2,7,11,15],18))