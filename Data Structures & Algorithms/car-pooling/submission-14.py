class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        numPassengers = []
        startPositions = []
        endPositions = []
        l,r = 0, 0 
        count = capacity

        for trip in trips:
            numPassengers.append(trip[0])
            startPositions.append(trip[1])
            endPositions.append(trip[2])

        tempStartArr = zip(numPassengers, startPositions)
        sortedStartArr = sorted(tempStartArr, key=lambda x: x[1])
        #print(sortedZippedArr)
        tempEndArr = zip(numPassengers, endPositions)
        sortedEndArr = sorted(tempEndArr, key=lambda x: x[1])
        #print(endPositions)

        while l < len(sortedStartArr) and r < len(sortedEndArr):
            #print(capacity, l, r)
            if sortedStartArr[l][1] < sortedEndArr[r][1]:
                capacity -= sortedStartArr[l][0]
                if capacity < 0:
                    return False
                l = l + 1
            else:
                capacity += sortedEndArr[r][0]
                r = r + 1
        
        return True
