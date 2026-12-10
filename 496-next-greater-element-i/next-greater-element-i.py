class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st = []
        nge = {}
        for i in nums2:
            while st and i > st[-1]:
                nge[st[-1]] = i
                st.pop()
            st.append(i)
        for i in st:
            nge[i] = -1
        return [nge[i] for i in nums1]