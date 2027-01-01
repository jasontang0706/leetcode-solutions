# 83. Remove Duplicates from Sorted List | Easy | 2025-09-23
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Bypass adjacent nodes with equal values in the sorted linked list.

class Solution:
    def deleteDuplicates(self, head):
        seen = set()
        recurring = set()
        current = head
        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else:
                current = current.next
        return head
