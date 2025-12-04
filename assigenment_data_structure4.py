#انشاء Node اساسيه
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

#انشاء كلاس بسيط
class LinkedList:
    def __init__(self):
        self.head = None
#اضافه عنصر بالبدايه
    def insert_at_head(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

#اضافه عنصر بالنهايه
    def insert_at_tail(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

#البحث عن عنصر
    def search(self, value):
        temp = self.head
        while temp:
            if temp.value == value:
                return True
            temp = temp.next
        return False
#حذف عنصر
    def delete(self, value):
        if not self.head:
            return

        # If head needs to be deleted
        if self.head.value == value:
            self.head = self.head.next
            return

        temp = self.head
        while temp.next:
            if temp.next.value == value:
                temp.next = temp.next.next
                return
            temp = temp.next

#طباعه العناصر
    def print_list(self):
        temp = self.head
        result = []
        while temp:
            result.append(temp.value)
            temp = temp.next
        print("Linked List =", result)
#حساب عدد العقد
    def count_nodes(self):
        temp = self.head
        count = 0
        while temp:
            count += 1
            temp = temp.next
        return count

#انشاء كلاس
ll = LinkedList()

ll.insert_at_head(10)
ll.insert_at_tail(20)
ll.insert_at_tail(30)

ll.print_list()          # يطبع القائمة
print(ll.search(20))     # يبحث عن القيمة 20
print(ll.search(50))     # يبحث عن قيمة غير موجودة
ll.delete(20)            # يحذف 20
ll.print_list()          # يطبع القائمة بعد الحذف
print(ll.count_nodes())  # يعد عدد العقد
