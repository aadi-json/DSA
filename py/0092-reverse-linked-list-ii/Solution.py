# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        
        if left == right:
            return head

        dummyNode = ListNode(0)
        dummyNode.next = head
        prevLeft = dummyNode

        for _ in range(1, left):
            prevLeft = prevLeft.next
        curr = prevLeft.next
        prev = None

        for _ in range(right - left + 1):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        leftNode = prevLeft.next
        prevLeft.next = prev
        leftNode.next = curr
        return dummyNode.next