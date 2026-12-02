# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        h = []
        heapq.heapify(h)
        for l in lists:
            while l:
                heapq.heappush(h, l.val)
                l = l.next

        res = temp = ListNode(None)
        while h:
            v = heapq.heappop(h)
            temp.next = ListNode(v)
            temp = temp.next
        return res.next