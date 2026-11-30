class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        combined = sorted(zip(position, speed), key=lambda x: x[0], reverse = True)
        # calculate how many turns itll take to reach the target, but if a later index will reach before a previous index, then pop that.
        
        stk = []
        for pos, spd in combined:
            val = (target - pos) / spd
            if not stk or val>stk[-1]:
                stk.append(val)
    
        # if a lower ttf is behind a higher ttf, we dont need it. ttf should be ascending only.
        
        
        return len(stk)
        



        
