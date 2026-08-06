# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        l3 = ListNode()
        base_node = l3
        next_val = 0
        while l1 or l2 or next_val != 0:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            value = val1 + val2 + next_val
            next_val, digit = divmod(value, 10)
            l3.next = ListNode(digit)
            l3 = l3.next
            if l2:
                l2 = l2.next
            if l1:
                l1 = l1.next
        return base_node.next
