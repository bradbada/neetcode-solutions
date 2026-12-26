# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # create the list by sorting collected nodes from original list of linked list
        # time: O(nlogn)
        # space: O(n)
        values = []
        for node in lists:
            while node:
                values.append(node.val)
                node = node.next
        
        values.sort()
        dummy = ListNode(0, None)
        curr = dummy
        for val in values:
            curr.next = ListNode(val, None)
            curr = curr.next
        
        return dummy.next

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


