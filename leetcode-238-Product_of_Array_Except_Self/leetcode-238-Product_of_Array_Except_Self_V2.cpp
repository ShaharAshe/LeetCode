#include <iostream>
#include <cstdlib>
#include <vector>


class Solution {
public:
    std::vector<int> productExceptSelf(std::vector<int>& nums) {
        std::vector<int> output(nums.size(), 1);
        int product_begin = 1,
            product_end = 1;
        for (int begin_i = 0, end_i = nums.size() - 1; begin_i < nums.size() && end_i >= 0; ++begin_i, --end_i) {
            output[begin_i] *= product_begin;
            output[end_i] *= product_end;
            product_begin *= nums[begin_i];
            product_end *= nums[end_i];
        }
        return output;
    }
};



int main(){
    std::vector<int> nums = {1, 2, 3, 4};

    auto result = Solution().productExceptSelf(nums);

    std::cout << "[";
    for (size_t i = 0; i < result.size(); ++i)
    {
        std::cout << result[i];
        if(i != (result.size() - 1)){
            std::cout << ", ";
        }
    }
    std::cout << "]" << std::endl;
    
    return EXIT_SUCCESS;
}