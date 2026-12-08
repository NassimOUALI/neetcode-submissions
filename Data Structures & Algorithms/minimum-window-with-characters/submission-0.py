class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        need_map = Counter(t)
        window_map = defaultdict(int)

        have = 0
        need = len(need_map)

        res = [-1, -1]
        res_len = float("inf")
        l = 0

        for r in range(len(s)):
            ch = s[r]
            window_map[ch] += 1

            # Check if this character just hit its exact required frequency
            if ch in need_map and window_map[ch] == need_map[ch]:
                have += 1

            # Shrink from the left while the window remains valid
            while have == need:
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = r - l + 1

                left_ch = s[l]
                window_map[left_ch] -= 1
                if left_ch in need_map and window_map[left_ch] < need_map[left_ch]:
                    have -= 1
                l += 1

        l, r = res
        return s[l : r + 1] if res_len != float("inf") else ""