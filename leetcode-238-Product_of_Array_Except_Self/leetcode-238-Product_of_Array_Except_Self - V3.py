class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        output: list[int] = [1] * len(nums)
        for i in range(1, len(nums)):
            output[i] = output[i - 1] * nums[i - 1]
        product_right: int = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= product_right
            product_right *= nums[i]
        return output


if __name__ == "__main__":
    nums: list[int] = [1,2,3,4]
    result = Solution().productExceptSelf(nums)
    print(result)
