"""LeetCode 2 — Add Two Numbers (Medium)
Approach: Add corresponding digits with a carry and build a new linked list.
Time: O(max(m, n)); space: O(max(m, n)) for the result.
"""
# LeetCode provides the ListNode definition.
class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0
        while l1 or l2 or carry:
            first = l1.val if l1 else 0
            second = l2.val if l2 else 0
            total = first + second + carry
            carry = total // 10
            current.next = ListNode(total % 10)
            current = current.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next
