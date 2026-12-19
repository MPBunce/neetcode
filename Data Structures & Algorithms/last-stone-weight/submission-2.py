class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = [-1 * x for x in stones]
        heapq.heapify(h)
        #print(h)
        while len(h) > 1:
            one, two = -heapq.heappop(h), -heapq.heappop(h)
            #print(one, two)
            remainder = one - two
            print(remainder)
            if remainder == 0:
                heapq.heappush(h, 0)
            else:
                heapq.heappush(h, -remainder)
        
        return -h[0]
