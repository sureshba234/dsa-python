def largest_sum(nums):
    best = nums[0]
    total_sum = 0
    for i in range(len(nums)):
        total_sum = total_sum + nums[i]
        best = max(best,total_sum)
        if total_sum < 0:
            total_sum = 0

    return best
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(largest_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
