#include <iostream>
#include <cstdlib>
#include <vector>


class Solution {
public:
    int maxProfit(std::vector<int>& prices) {
        int min_val = prices[0],
            max_val = prices[0],
            max_profit = 0;
        for (auto& val : prices) {
            if (val < min_val) {
                min_val = val;
                max_val = val;
            } else if (max_val < val) {
                max_val = val;
                max_profit = std::max(max_profit, max_val - min_val);
            }
        }
        return max_profit;
    }
};


int main(){
    std::vector<int> prices = {7,1,5,3,6,4};

    auto result = Solution().maxProfit(prices);
    std::cout << result << std::endl;

    return EXIT_SUCCESS;
}