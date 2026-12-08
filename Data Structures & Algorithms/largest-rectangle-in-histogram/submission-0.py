class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        m_a = 0
        stack = [] #pair (index, height)

        for i, h in enumerate(heights):
            start = i 
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                m_a = max(m_a, height * (i- index))
                start = index
            stack.append((start, h))
        for i, h in stack:
            m_a = max(m_a, h * (len(heights)-i))
        return m_a