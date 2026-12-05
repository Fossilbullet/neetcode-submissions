class LRUCache:

    def __init__(self, capacity: int):
        self.nodes = 0
        self.capacity = capacity
        self.hashm = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.hashm:
            node = self.hashm[key]
            self.removeNode(node)
            self.hashm[key] = node
            self.insertFront(node)
            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.hashm:
            node = self.hashm[key]
            self.removeNode(node)
            node.val = value
            self.hashm[key] = node
            self.insertFront(node)
            
        else:
            if self.nodes == self.capacity:
                self.removeNode(self.tail.prev)
                self.nodes -= 1

            node = Node(key, value)
            self.insertFront(node)
            self.nodes += 1

        return None
    
    def removeNode(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        del self.hashm[node.key]


    def insertFront(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
        self.hashm[node.key] = node

class Node:
    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.prev = None
        self.next = None
