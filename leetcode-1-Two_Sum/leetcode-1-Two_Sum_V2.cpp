#include <cstdlib>
#include <iostream>
#include <vector>
#include <unordered_map>


class Solution {
public:
    std::vector<int> twoSum(std::vector<int>& nums, int target) {
        std::unordered_map<int, int> bucket;
        for (int i = 0; i < nums.size(); ++i) {
            if(auto search = bucket.find(target - nums[i]); search != bucket.end()) {
                return std::vector<int>{search->second, i};
            }
            bucket.emplace(nums[i], i);
        }
        return std::vector<int>{};
    }
};


int main(int argc, char const *argv[])
{
    std::vector<int> nums = {2,7,11,15};
    int target = 9;

    auto result = Solution().twoSum(nums, target);

    std::cout << "[";
    for (int i = 0; i < result.size(); ++i) {
        std::cout << i;
        if (i < (result.size() - 1)) {
            std::cout << ", ";
        }
    }
    std::cout << "]" << std::endl;

    return EXIT_SUCCESS;
}


