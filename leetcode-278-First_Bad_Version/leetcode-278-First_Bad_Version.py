#include <iostream>
#include <cstdlib>


# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        start: int = 1
        end: int = n
        while start < end:
            middle: int = start + (end - start) // 2
            if isBadVersion(middle):
                end = middle
            else:
                start = middle + 1
        return end

if __name__ == "__main__":
    pass