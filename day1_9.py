def reverse_list(nums):
    reversed_list = []
    for i in range((len(nums)-1), -1, -1):
        reversed_list.append(nums[i])
    return reversed_list
nums = list(map(int,input("Enter the numers with space:").split()))
print(reverse_list(nums))