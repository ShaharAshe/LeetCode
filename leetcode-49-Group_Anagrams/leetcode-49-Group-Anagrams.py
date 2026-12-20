class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        bucket: dict[tuple[int], list[str]] = {}
        for word in strs:
            key: list[int] = [0] * 26
            for c in word:
                key[ord(c) - ord('a')] += 1
            bucket.setdefault(tuple(key), []).append(word)
        result: list[list[str]] = []
        for val in bucket.values():
            result.append(val)
        return result


if __name__ == "__main__":
    strs: list[str] = ["eat","tea","tan","ate","nat","bat"]

    result = Solution().groupAnagrams(strs)
    print(result)
