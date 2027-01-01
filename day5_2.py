def runningSum(self, nums: list[int]) -> list[int]:
        r_s = [nums[0]]
        for i in range(1,len(nums)):
            r_s.append(r_s[i-1]+nums[i])
        return r_s

print(runningSum[1,2,3,4])