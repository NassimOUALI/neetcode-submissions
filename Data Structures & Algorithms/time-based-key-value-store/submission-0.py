class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        pairs = self.store[key]
        n = len(pairs)
        l = 0
        r = n - 1
        res = ""

        while l <= r:
            m = l + (r - l) // 2
            mid_ts, mid_val = pairs[m]

            if mid_ts <= timestamp:
                res = mid_val
                l = m + 1
            else:
                r = m - 1    
        return res