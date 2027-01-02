"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    # references to existing nodes and their copies
    key: dict['Node', 'Node'] = {}

    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # 'head' is None
        if (head is None):
            return None
        
        if (head in self.key):
            return self.key[head]

        # Create new copy node
        copied_node = Node(head.val)

        # Add new reference pair
        self.key[head] = copied_node

        # Set references
        copied_node.next = self.copyRandomList(head.next)
        copied_node.random = self.copyRandomList(head.random)

        return copied_node