class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        f = {}
        d = {}
        s = s.split()
        if len(pattern) != len(s):
            return False
        for i in range(len(pattern)):
            a = pattern[i]
            b = s[i]
            if a in f and f[a] != b:
                return False
            if b in d and d[b] != a:
                return False
            f[a] = b
            d[b] = a
        return True