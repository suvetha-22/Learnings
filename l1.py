prev=None
curr=head
while curr is None:
    nxt=curr.next
    curr.next=prev
    prev=curr
    curr=nxt
return prev
