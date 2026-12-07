class Solution:
    def reorderList(self, head):
        if not head or not head.next: return
        slow=fast=head
        while fast and fast.next: slow=slow.next; fast=fast.next.next
        cur,prev=slow.next,None; slow.next=None
        while cur:
            nxt=cur.next; cur.next=prev; prev=cur; cur=nxt
        a,b=head,prev
        while b:
            x,y=a.next,b.next; a.next=b; b.next=x; a,b=x,y
