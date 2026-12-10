class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        A=0
        for i in range(len(nums)):
            A=A ^nums[i]
        return A