class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        o = 0
        l, r = 0, len(height)-1
        Max_Left, Max_Right = height[l], height[r]
        while l < r:
            if Max_Left < Max_Right:
                l += 1
                Max_Left = max(Max_Left, height[l])
                o += Max_Left - height[l]
            else:
                r -= 1
                Max_Right = max(Max_Right, height[r])
                o += Max_Right - height[r]
        return o

            

