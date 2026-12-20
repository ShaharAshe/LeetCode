#include <cstdlib>
#include <iostream>
#include <string>
#include <unordered_map>
#include <stack>


class Solution {
public:
    bool isValid(std::string s) {
        std::unordered_map<char, char> pairs = {
            {'(',')'},
            {'{', '}'},
            {'[',']'}
        };
        std::stack<char> seen;
        for (auto& c : s) {
            if (c == '(' || c == '{' || c == '[') {
                seen.push(c);
            } else {
                if (seen.empty()) {
                    return false;
                }
                if (auto search = pairs.find(seen.top()); search != pairs.end() && search->second == c) {
                    seen.pop();
                } else {
                    return false;
                }
            }
        }
        if (seen.empty()) {
            return true;
        }
        return false;
    }
};

int main(int argc, char const *argv[])
{
    std::string s = "()";
    
    auto result = Solution().isValid(s);
    std::cout << result << std::endl;
    
    return EXIT_SUCCESS;
}
