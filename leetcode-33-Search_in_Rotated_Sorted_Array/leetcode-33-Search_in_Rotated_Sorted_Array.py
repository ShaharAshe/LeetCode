class Solution:
    def search(self, nums: list[int], target: int) -> int:
        start: int = 0
        end: int = len(nums) - 1
        while start <= end:
            mid: int = start + (end - start) // 2
            if nums[start] > nums[mid]:
                if target < nums[mid] or target > nums[end]:
                    end = mid - 1
                    continue
                start = mid
            else:
                if target > nums[mid] or target < nums[start]:
                    start = mid + 1
                    continue
                end = mid
            mid = start + (end - start) // 2
            if nums[mid] == target: return mid
            if nums[mid] < target:
                start = mid + 1
            else:
                end = mid - 1
        return end if start <= end else -1


if __name__ == "__main__":
    nums: list[int] = [4,5,6,7,0,1,2]
    target: int = 0

    result = Solution().search(nums, target)
    print(result)
