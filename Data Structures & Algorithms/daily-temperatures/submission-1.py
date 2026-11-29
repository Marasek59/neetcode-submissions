class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        l = len(temperatures)
        result = [0] * l
        stack =[]
        for i, t in enumerate(temperatures):
            while stack and t > temperatures[stack[-1]]:
                p_d = stack.pop()
                result[p_d] = i - p_d
            stack.append(i)
        return result