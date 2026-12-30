class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return None

        length = 0
        curr = head

        while curr is not None:
            length += 1
            curr = curr.next

        middle = length // 2

        curr = head

        for i in range(middle - 1):
            curr = curr.next

        curr.next = curr.next.next

        return head
