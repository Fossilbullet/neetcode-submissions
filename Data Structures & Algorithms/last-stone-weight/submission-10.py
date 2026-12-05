class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if(len(stones) == 1):
            return stones[0]

        for i in range(0, len(stones)):
            stones[i] = -stones[i]

        maxHeap = stones
        heapq.heapify(maxHeap)

        while(len(maxHeap) > 1):
            y = abs(heapq.heappop(stones))
            x = abs(maxHeap[0])
            if(x == y):
                heapq.heappop(stones)
            elif(x<y):
                heapq.heappop(stones)
                heapq.heappush(maxHeap, -(y-x))
        
        if(len(maxHeap) == 1):
            return abs(maxHeap[0])
        else:
            return 0
