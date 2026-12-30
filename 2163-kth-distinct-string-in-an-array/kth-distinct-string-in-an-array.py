class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f = {}
        for i in arr:
            if i in f:
                f[i] += 1
            else:
                f[i] = 1
        a = []
        for i in f:
            if f[i] == 1:
                a.append(i)
        if len(a) < k:
            return ""
        else:
            return a[k-1]
