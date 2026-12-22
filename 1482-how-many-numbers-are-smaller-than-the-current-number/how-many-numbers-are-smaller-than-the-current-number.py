class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        n = len(nums)
        a = []
        c = 0
        for i in range(n):
            for j in range(n):
                if nums[i] > nums[j]:
                    c += 1   
            a.append(c)
            c = 0
        return a         