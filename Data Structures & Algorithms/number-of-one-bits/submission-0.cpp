class Solution {
public:
    int hammingWeight(uint32_t n) {
        std::ios_base::sync_with_stdio(false);
        std::cin.tie(nullptr);
        int count = 0;

        while (n != 0) {
            n &= (n - 1);   // Clears the lowest set '1' bit
            count++;
        }

        return count;
    }
};