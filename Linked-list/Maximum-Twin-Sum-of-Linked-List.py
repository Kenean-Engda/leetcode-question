class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        max_sum = 0
        reverse = []
        curr = head

        while curr is not None:
            reverse.append(curr.val)
            curr = curr.next

        curr = head

        for i in range(len(reverse) // 2):
            max_sum = max(max_sum, curr.val + reverse.pop())
            curr = curr.next

        return max_sum
