class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        firstPickup = float("inf")
        lastDropoff = float("-inf")

        for trip in trips:
            firstPickup = min(trip[1], firstPickup)
            lastDropoff = max(trip[2], lastDropoff)
        
        print(firstPickup, lastDropoff)
        arr = [0] * (lastDropoff-firstPickup+1)

        for trip in trips:
            arr[trip[1]-firstPickup] += trip[0]
            arr[trip[2]-firstPickup] -= trip[0]
        
        count = capacity
        for element in arr:
            count -= element
            if count < 0:
                return False
        
        return True