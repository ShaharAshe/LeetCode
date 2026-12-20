from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph: list[list[int]] = [[] for _ in range(numCourses)]
        count_req: list[int] = [0] * numCourses
        for course, req in prerequisites:
            graph[course].append(req)
            count_req[req] += 1
        queue = deque(node for node in range(len(count_req)) if count_req[node] == 0)
        visited: int = 0
        while queue:
            node: int = queue.popleft()
            visited += 1
            for v in graph[node]:
                count_req[v] -= 1
                if count_req[v] == 0:
                    queue.append(v)
        return visited == numCourses


if __name__ == "__main__":
    numCourses: int = 2
    prerequisites: list[list[int]] = [[1,0]]

    result = Solution().canFinish(numCourses, prerequisites)
    print(result)
