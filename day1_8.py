def find_largest(nums):
    largest = nums[0]
    for x in nums:
        if x > largest:
            largest = x
    return largest

nums = list(map(int, input("enter numbers: ").split()))
print(find_largest(nums))