def max_area(nums):
    l,r,best = 0,len(nums)-1,0
    while l < r:
        best = max(best,(r-l)*min(nums[l],nums[r]))
        if nums[l] < nums[r]:
            l +=1
        else:
            r -= 1
    return best
print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))