class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        max_val: int = 0
        for start, _ in intervals:
            max_val = max(max_val, start)
        bucket: list[list[int]] = [[] for _ in range(max_val + 1)]
        for inter in intervals:
            bucket[inter[0]].append(inter)
        output: list[list[int]] = []
        last_end: int = -1
        last_start: int = -1
        for i, inter in enumerate(bucket):
            if len(inter) == 0: continue
            start: int = i
            max_end: int = 0
            for _, end in inter:
                max_end = max(max_end, end)
            if last_end == -1:
                last_end = max_end
                last_start = start
            elif last_end >= start:
                last_end = max(last_end, max_end)
            else:
                output.append([last_start, last_end])
                last_end = max_end
                last_start = start
        output.append([last_start, last_end])
        return output


if __name__ == "__main__":
    intervals: list[list[int]] = [[1,3],[2,6],[8,10],[15,18]]

    result = Solution().merge(intervals)
    print(result)
