# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

# fast her adımda iki, slow bir node ilerler; döngü varsa fast döngüde dönerken slow'u yakalar, yoksa listenin sonuna ulaşır.
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                return True
        return False


# Kötü çözüm: ziyaret edilen node'ların .next'ini dummy'ye çevirerek işaretliyor,
# bu yüzden linked list'i yok ediyor (fonksiyondan sonra liste kullanılamaz).
#
# class Solution:
#     def hasCycle(self, head: Optional[ListNode]) -> bool:
#         dummy = ListNode(0)
#         while head:
#             if head.next is dummy:
#                 return True
#             else:
#                 nxt = head.next
#                 head.next = dummy
#                 head = nxt
#         return False
