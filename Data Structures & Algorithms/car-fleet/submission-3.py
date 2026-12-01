class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        s_t = 0.0
        order = sorted(range(len(position)), key=position.__getitem__, reverse=True)
        for i in order:
            t = (target - position[i]) / speed[i]
            if t > s_t:
                fleets += 1
                s_t = t
        return fleets