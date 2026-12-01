class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        time_at_pos = [0.0] * target
        
        for p, s in zip(position, speed):
            time_at_pos[p] = (target - p) / s
            
        fleets = 0
        slowest_time = 0.0
        
        for time in reversed(time_at_pos):
            if time > slowest_time:
                fleets += 1
                slowest_time = time
                
        return fleets