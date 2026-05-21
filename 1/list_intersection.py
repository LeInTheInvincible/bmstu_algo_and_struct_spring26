def get_intersection_node(head_1, head_2):

    if not head_1 or not head_2:
        return None

    pointer_1 = head_1
    pointer_2 = head_2

    while pointer_1 != pointer_2:
        pointer_1 = pointer_1.next if pointer_1 else head_2
        pointer_2 = pointer_2.next if pointer_2 else head_1

    return pointer_1




class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def make_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    curr = head
    for v in values[1:]:
        curr.next = ListNode(v)
        curr = curr.next
    return head


common = make_list([8, 4, 5])
head1 = make_list([4, 1])
head1.next.next = common
head2 = make_list([5, 6, 1])
head2.next.next.next = common
assert get_intersection_node(head1, head2).val == 8
