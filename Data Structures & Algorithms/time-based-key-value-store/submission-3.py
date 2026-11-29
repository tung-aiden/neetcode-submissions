class TimeMap:

    def __init__(self):
        self.t_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.t_map[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # search through map and find highest timestamp
        res = ""
        values = self.t_map[key]

        l, r = 0, len(values) - 1
        while l <= r:
            m = (l + r) // 2
            if values[m][1] < timestamp:
                res = values[m][0]
                l = m + 1
            elif values[m][1] > timestamp:
                r = m - 1
            else:
                return values[m][0]

        return res