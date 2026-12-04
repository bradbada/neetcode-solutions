# class LRUCache:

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

from collections import OrderedDict
class LRUCache:

    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
        

