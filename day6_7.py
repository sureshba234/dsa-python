def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        expected = n * (n + 1) // 2    # sum of 0 to n
        actual = sum(nums)
        return expected - actual