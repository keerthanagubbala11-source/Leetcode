class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        f = {}
        d = {}
        for i in range(len(s)):
            a = s[i]
            b = t[i]
            if a in f and f[a] != b:
                return False
            if b in d and d[b] != a:
                return False
            f[a] = b
            d[b] = a
        return True