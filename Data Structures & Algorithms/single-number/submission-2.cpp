class Solution {
public:
    int singleNumber(vector<int>& nums) {
        std::ios_base::sync_with_stdio(false);
        std::cin.tie(nullptr);
        int res = 0;
        for (int num : nums) {
            res = res ^ num;
        }
        return res;
    }
};
