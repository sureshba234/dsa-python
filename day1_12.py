def second_largest(nums):
    largest = float("-inf")
    second = float("-inf")
    for x in nums:
        if x > largest:
            second = largest
            largest = x

        elif x > second and x != largest:
            second = x
    return second
print(second_largest([10,5,10,8]))