class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set: set[int] = set(nums)
        longest_length: int = 0
        for num in num_set:
            if (num - 1) in num_set: continue
            next_num: int = num + 1
            while next_num in num_set:
                next_num += 1
            longest_length = max(longest_length, (next_num - num))
        return longest_length


if __name__ == "__main__":
    nums: list[int] = [100,4,200,1,3,2]

    result = Solution().longestConsecutive(nums)
    print(result)
