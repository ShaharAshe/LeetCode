#include <iostream>
#include <cstdlib>
#include <vector>


struct ListNode {
    int val;
    ListNode *next;
    ListNode(int x) : val(x), next(NULL) {}
};

class Solution {
public:
    void deleteNode(ListNode* node) {
        node->val = node->next->val;
        ListNode* next_node = node->next;
        node->next = next_node->next;
        delete next_node;
    }
};



int main(){
    std::vector<int> head_vec = {4, 5, 1, 9};
    ListNode* head = nullptr;
    ListNode* temp_head = nullptr;
    for (int h : head_vec) {
        if (!head) {
            head = new ListNode(h);
            temp_head = head;
        } else {
            temp_head->next = new ListNode(h);
            temp_head = temp_head->next;
        }
    }
    
    auto result = Solution();
    result.deleteNode(head->next);

    temp_head = head;
    std::cout << "[";
    while (temp_head) {
        std::cout << temp_head->val;
        temp_head = temp_head->next;
        if (temp_head) {
            std::cout << ", ";
        }
    }
    std::cout << "]";
    
    return EXIT_SUCCESS;
}