# class LRUCache:
#     # time: O(n) for each put and get
#     # space: O(n)
#     def __init__(self, capacity: int):
#         self.cache = []
#         self.capacity = capacity

#     def get(self, key: int) -> int:
#         for pair in self.cache:
#             k, v = pair[0], pair[1]
#             if k == key:
#                 self.cache.remove(pair)
#                 self.cache.append(pair)
#                 return v
#         return -1

#     def put(self, key: int, value: int) -> None:
#         for pair in self.cache:
#             k, v = pair[0], pair[1]
#             if k == key:
#                 self.cache.remove(pair)
#                 self.cache.append([key, value])
#                 return
#         if len(self.cache) >= self.capacity:
#             self.cache.pop(0)
#         self.cache.append([key, value])

# from collections import OrderedDict
# class LRUCache:
#     # using OrderedDict that has move_to_end and popitem with O(1) time
#     # time: O(1) for each put and get
#     # space: O(n)
#     def __init__(self, capacity: int):
#         self.cache = OrderedDict()
#         self.capacity = capacity

#     def get(self, key: int) -> int:
#         if key not in self.cache:
#             return -1
#         self.cache.move_to_end(key)
#         return self.cache[key]

#     def put(self, key: int, value: int) -> None:
#         if key in self.cache:
#             self.cache.move_to_end(key)
#         self.cache[key] = value
#         if len(self.cache) > self.capacity:
#             self.cache.popitem(last=False)
class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:
    # use hashmap for O(1) key-value node access
    # use doubly-linked list to modify key-value node in O(1) with the reference
    # to the front and back pointers
    def __init__(self, capacity: int):
        # initialize front and back dummies
        self.front = Node(-1,-1)
        self.back = Node(-1, -1)
        self.front.next = self.back
        self.back.prev = self.front

        self.mp = {}
        self.capacity = capacity
    
    def remove(self, node):
        before = node.prev
        after = node.next
        before.next = after
        after.prev = before
    
    def add_to_back(self, node):
        before_back = self.back.prev
        before_back.next = node
        node.prev = before_back
        node.next = self.back
        self.back.prev = node
        
    def get(self, key: int) -> int:
        if key not in self.mp:
            return -1
        # front <-> prev <-> node(key) <-> next <-> back
        node = self.mp[key]
        self.remove(node)
        self.add_to_back(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        if key not in self.mp:
            if len(self.mp) >= self.capacity:
                evicted_node = self.front.next
                del self.mp[evicted_node.key]
                self.remove(evicted_node)
            node = Node(key, value)
            self.mp[key] = node
            self.add_to_back(node)
        else:
            node = self.mp[key]
            node.val = value
            self.remove(node)
            self.add_to_back(node) 


