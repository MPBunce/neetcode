class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.kth = k
        self.heap = [n for n in nums]
        heapq.heapify(self.heap)

    def add(self, val: int) -> int:
        print(self.heap)
        heapq.heappush(self.heap, val)
        while len(self.heap) > self.kth:
            a = heapq.heappop(self.heap)
        print(self.heap)
        return self.heap[0]