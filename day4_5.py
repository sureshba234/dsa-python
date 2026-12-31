def no_duplicate(nums):
    if not nums:
        return 0
    l = 0
    for r in range(len(nums)):
        if nums[r]!=nums[l]:
            l+=1
            nums[l]=nums[r]

    return l+1

print(no_duplicate([0,0,1,1,2]))