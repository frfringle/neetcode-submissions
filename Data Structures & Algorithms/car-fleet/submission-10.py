class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        combined = sorted(zip(position, speed), key=lambda x: x[0], reverse = True)
        # calculate how many turns itll take to reach the target, but if a later index will reach before a previous index, then pop that.
        ttf = [] # turns to finish
        for pos, spd in combined:
            ttf.append((target - pos) / spd)
    
        # if a lower ttf is behind a higher ttf, we dont need it. ttf should be ascending only.
        stk = []
        for t in ttf:
            if not stk or t > stk[-1]:
                stk.append(t)
        
        return len(stk)
        



        
