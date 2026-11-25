class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts: dict[int, int] = {}
        bigest: int = 0
        for n in nums:
            counts[n] = counts.get(n, 0) + 1
            bigest = max(counts[n], bigest)
        buckets: list[list[int]] = [[] for _ in range(bigest + 1)]
        for key, val in counts.items():
            buckets[val].append(key)
        result: list[int] = []
        for i in range(len(buckets)-1, -1, -1):
            result += buckets[i]
            if len(result) == k:
                return result
        return result

if __name__ == "__main__":
    nums: list[int] = [1,1,1,2,2,3]
    k: int = 2

    result = Solution().topKFrequent(nums, k)
    print(result)
    