class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = {}
        for i in s:
            if i in d.keys():
                d[i] += 1
            else:
                d[i] = 1
        e = ""
        for i in d:
            if d[i] == 1:
                e = i
                break
        for i in range(len(s)):
            if s[i] == e:
                return i
        return -1
