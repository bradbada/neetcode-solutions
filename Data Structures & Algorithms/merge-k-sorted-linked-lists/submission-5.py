# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # # create the list by sorting collected nodes from original list of linked list
        # # time: O(nlogn)
        # # space: O(n)
        # values = []
        # for node in lists:
        #     while node:
        #         values.append(node.val)
        #         node = node.next
        
        # values.sort()
        # dummy = ListNode(0, None)
        # curr = dummy
        # for val in values:
        #     curr.next = ListNode(val, None)
        #     curr = curr.next
        
        # return dummy.next

        # # pick the smallest node from list of linked list - greedy approach
        # # time: O(n*k), n is a total number of across k lists, k is a number of lists
        # # space: O(n)
        # result = ListNode(0, None)
        # curr = result
        # n = len(lists)
        # while True:
        #     minIdx = -1
        #     for i in range(n):
        #         if not lists[i]:
        #             continue
        #         if minIdx == -1 or lists[minIdx].val > lists[i].val:
        #             minIdx = i
            
        #     if minIdx == -1:
        #         break
        #     curr.next = lists[minIdx]
        #     lists[minIdx] = lists[minIdx].next
        #     curr = curr.next
        # return result.next;

    #     # merge lists one by one
    #     # time: O(n*k), since n + 2n + 3n + kn = n(1 + 2 + 3 + ... + k) = nk^2 = (n*k) * k = N (total nums of nodes) * k = Nk
    #     # space:
    #     if not lists:
    #         return None
        
    #     merged = lists[0]
    #     for i in range(1, len(lists)):
    #         merged = self.mergeTwoLists(merged, lists[i])
        
    #     return merged
    
    # def mergeTwoLists(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    #     dummy = ListNode()
    #     curr = dummy 

    #     while l1 and l2:
    #         if l1.val < l2.val:
    #             curr.next = l1
    #             l1 = l1.next
    #         else:
    #             curr.next = l2
    #             l2 = l2.next
    #         curr = curr.next

    #     if l1:
    #         curr.next = l1
    #     if l2:
    #         curr.next = l2
        
    #     return dummy.next

    #     # merge lists one by one
    #     # time: O(n*k), since n + 2n + 3n + kn = n(1 + 2 + 3 + ... + k) = nk^2 = (n*k) * k = N (total nums of nodes) * k = Nk
    #     # space:
    #     if not lists:
    #         return None
        
    #     merged = lists[0]
    #     for i in range(1, len(lists)):
    #         merged = self.mergeTwoLists(merged, lists[i])
        
    #     return merged
    
    # def mergeTwoLists(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    #     dummy = ListNode()
    #     curr = dummy 

    #     while l1 and l2:
    #         if l1.val < l2.val:
    #             curr.next = l1
    #             l1 = l1.next
    #         else:
    #             curr.next = l2
    #             l2 = l2.next
    #         curr = curr.next

    #     if l1:
    #         curr.next = l1
    #     if l2:
    #         curr.next = l2
        
    #     return dummy.next    

        # merge lists by pairs similar to divide and conquer in the merge sort's merge stage 
        # time: O(n*logk)
        # space:
        if not lists:
            return None
        
        step = 1
        while step < len(lists):
            for i in range(0, len(lists) - step, step * 2):
                lists[i] = self.mergeTwoLists(lists[i], lists[i + step])
            step *= 2
        return lists[0]
    
    def mergeTwoLists(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy 

        while l1 and l2:
            if l1.val < l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next

        if l1:
            curr.next = l1
        if l2:
            curr.next = l2
        
        return dummy.next    







