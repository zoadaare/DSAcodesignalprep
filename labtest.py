from multiprocessing import dummy
from typing import Optional


class ListNode:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = ListNode(value)
        self.head = new_node
        self.length = 1

    def append(self, value):
        new_node = ListNode(value)
        if self.length == 0:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.length += 1
        return True

    def print_list(self):
        values = []
        temp = self.head
        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next
        result = " -> ".join(values) if values else "Empty"
        print(result + " -> None")
        return result

    def make_empty(self):
        self.head = None
        self.length = 0

    def reverse_between(self, start_index, end_index):
        if start_index >= self.length or end_index >= self.length or start_index > end_index:
            return
        dummy = ListNode(None)
        dummy.next = self.head
        prev = dummy

        for _ in range(start_index):
            prev = prev.next

        current = prev.next

        for _ in range(end_index - start_index):
            temp = current.next
            current.next = temp.next
            temp.next = prev.next
            prev.next = temp
        self.head = dummy.next

    def reverse(self):
        prev: ListNode = None
        current = self.head

        while current:
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp

        self.head = prev

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return None

        dummy = ListNode(None)
        dummy.next = head
        prev_group_end = dummy

        while True:
            # Check if there are k nodes ahead
            temp = prev_group_end
            for i in range(k):
                temp = temp.next
                if not temp:
                    return dummy.next

            # Reverse k nodes
            current = prev_group_end.next
            prev = None

            for i in range(k):
                next_temp = current.next
                current.next = prev
                prev = current
                current = next_temp

            # Connect the reversed group
            next_group_start = prev_group_end.next
            prev_group_end.next = prev
            next_group_start.next = current
            prev_group_end = next_group_start


        return dummy.next


if __name__ == "__main__":
    linked_list = LinkedList(1)
    linked_list.append(2)
    linked_list.append(3)
    linked_list.append(4)
    linked_list.append(5)

    print("Original linked list: ")
    linked_list.print_list()

    # Reverse a sublist within the linked list
    linked_list.reverse_between(2, 4)
    print("Reversed sublist (2, 4): ")
    linked_list.print_list()

    # Reverse another sublist within the linked list
    linked_list.reverse_between(0, 4)
    print("Reversed entire linked list: ")
    linked_list.print_list()

    # Reverse a sublist of length 1 within the linked list
    linked_list.reverse_between(3, 3)
    print("Reversed sublist of length 1 (3, 3): ")
    linked_list.print_list()

    # Reverse an empty linked list
    empty_list = LinkedList(0)
    empty_list.make_empty()
    empty_list.reverse_between(0, 0)
    print("Reversed empty linked list: ")
    empty_list.print_list()

    linked_list2 = LinkedList(1)
    linked_list2.append(2)
    linked_list2.append(3)
    linked_list2.append(4)
    linked_list2.append(5)

    print("Original linked list: ")
    linked_list2.print_list()

    print("Reversed linked list: ")
    linked_list2.reverse()
    linked_list2.print_list()

    linked_list3 = LinkedList(1)
    linked_list3.append(2)
    linked_list3.append(3)
    linked_list3.append(4)
    linked_list3.append(5)
    linked_list3.append(6)
    linked_list3.append(7)
    linked_list3.append(8)
    linked_list3.append(9)

    print("Original linked list: ")
    linked_list3.print_list()

    # Reverse in groups of 3
    linked_list3.head = linked_list3.reverseKGroup(linked_list3.head, 3)
    print("Reversed in groups of 3: ")
    linked_list3.print_list()

    # Create a new list for groups of 2 test
    linked_list4 = LinkedList(1)
    linked_list4.append(2)
    linked_list4.append(3)
    linked_list4.append(4)
    linked_list4.append(5)
    linked_list4.append(6)
    linked_list4.append(7)
    linked_list4.append(8)
    linked_list4.append(9)

    print("Original linked list: ")
    linked_list4.print_list()

    # Reverse in groups of 2
    linked_list4.head = linked_list4.reverseKGroup(linked_list4.head, 2)
    print("Reversed in groups of 2: ")
    linked_list4.print_list()

    # Create a new list for groups of 10 test
    linked_list5 = LinkedList(1)
    linked_list5.append(2)
    linked_list5.append(3)
    linked_list5.append(4)
    linked_list5.append(5)
    linked_list5.append(6)
    linked_list5.append(7)
    linked_list5.append(8)
    linked_list5.append(9)

    print("Original linked list: ")
    linked_list5.print_list()

    # Reverse in groups of 10 (greater than list length)
    linked_list5.head = linked_list5.reverseKGroup(linked_list5.head, 10)
    print("Reversed in groups of 10: ")
    linked_list5.print_list()

"""
    EXPECTED OUTPUT:
    ----------------
    Original linked list: 
    1 -> 2 -> 3 -> 4 -> 5 -> None
    Reversed sublist (2, 4): 
    1 -> 2 -> 5 -> 4 -> 3 -> None
    Reversed entire linked list: 
    3 -> 4 -> 5 -> 2 -> 1 -> None
    Reversed sublist of length 1 (3, 3): 
    3 -> 4 -> 5 -> 2 -> 1 -> None
    Reversed empty linked list: 
    Empty -> None

    Original linked list: 
    1 -> 2 -> 3 -> 4 -> 5 -> None
    Reversed linked list: 
    5 -> 4 -> 3 -> 2 -> 1 -> None

    Original linked list: 
    1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> None
    Reversed in groups of 3: 
    3 -> 2 -> 1 -> 6 -> 5 -> 4 -> 9 -> 8 -> 7 -> None
    Reversed in groups of 2: 
    2 -> 1 -> 4 -> 3 -> 6 -> 5 -> 8 -> 7 -> 9 -> None
    Reversed in groups of 10: 
    1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> None

"""
