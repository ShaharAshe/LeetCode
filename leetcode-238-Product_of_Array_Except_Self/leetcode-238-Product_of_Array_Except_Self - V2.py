class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        product_left: list[int] = [1]*len(nums)
        product_right: list[int] = [1]*len(nums)
        for i in range(1, len(nums)):
            product_left[i] = product_left[i - 1] * nums[i - 1]
            end_i: int = len(nums) - (i + 1)
            product_right[end_i] = product_right[end_i + 1] * nums[end_i + 1]
        for i in range(len(nums)):
            product_left[i] *= product_right[i]
        return product_left


if __name__ == "__main__":
    nums: list[int] = [1,2,3,4]
    result = Solution().productExceptSelf(nums)
    print(result)
