class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = []
        left = 1
        for i in range(len(nums)):
            answer.append(left)
            left *= nums[i]

        right = 1
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= right
            right *= nums[i]

        return answer