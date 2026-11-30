class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        output: list[int] = [1] * len(nums)
        product_left: int = 1
        product_right: int = 1
        for i in range(len(nums)):
            end_i: int = len(nums) - (i + 1)
            output[i] *= product_left
            output[end_i] *= product_right
            product_left *= nums[i]
            product_right *= nums[end_i]
        return output


if __name__ == "__main__":
    nums: list[int] = [1,2,3,4]
    result = Solution().productExceptSelf(nums)
    print(result)
