def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        n = len(s)
        l, r = 0, 0
        d = {}
        while r < n:
            cur = s[r]
            if cur in d:
                l = d[cur] + 1
                d[cur] = r
                r += 1
            else:
                d[cur] = r
                if r - l + 1 > res:
                    res = r - l + 1
                r += 1
        return res

def main():
    s = "ccbbcc"
    print(lengthOfLongestSubstring(None, s))
if __name__ == "__main__":
    main()