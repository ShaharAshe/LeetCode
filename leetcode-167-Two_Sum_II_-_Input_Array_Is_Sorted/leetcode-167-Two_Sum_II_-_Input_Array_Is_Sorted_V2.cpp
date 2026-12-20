#include <iostream>
#include <cstdlib>
#include <vector>


class Solution {
public:
    std::vector<int> twoSum(std::vector<int>& numbers, int target) {
        int i_begin = 0,
            i_end = numbers.size() - 1;
        while (i_begin < i_end) {
            int sum_val = numbers[i_begin] + numbers[i_end];
            if (sum_val > target) {
                --i_end;
            } else if (sum_val < target) {
                ++i_begin;
            } else {
                return std::vector<int>{i_begin + 1, i_end + 1};
            }
        }
        return std::vector<int>{};
    }
};


int main(){
    std::vector<int> numbers = {2,7,11,15};
    int target = 9;

    auto result = Solution().twoSum(numbers, target);
    
    std::cout << "[";
    for (size_t i = 0; i<result.size(); ++i)
    {
        std::cout << result[i];
        if(i!=(result.size()-1))
        {
            std::cout << ",";
        }
    }
    std::cout << "]" << std::endl;
    
    return EXIT_SUCCESS;
}