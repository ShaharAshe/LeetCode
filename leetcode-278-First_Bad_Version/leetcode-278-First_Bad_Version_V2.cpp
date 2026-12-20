#include <iostream>
#include <cstdlib>


// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    Solution(int bad) : _bad(bad) {}
    int firstBadVersion(int n) {
        int start = 1,
            end = n;
        while (start < end) {
            int middle = start + (end - start) / 2;
            if (isBadVersion(middle)) {
                end = middle;
            } else {
                start = middle + 1;
            }
        }
        return end;
    }
private:
bool isBadVersion(int mid) {
    if(this->_bad<=mid)
        return true;
    return false;
    }

    int _bad;
};


int main(){
    int n = 5;
    int bad = 4;

    auto res = Solution(bad).firstBadVersion(n);
    
    std::cout << res << std::endl;

    return EXIT_SUCCESS;
}