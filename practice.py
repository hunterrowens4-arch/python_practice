name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

senders = {}

for line in handle:
    if not line.startswith('From '):
        continue
    sender = line.split()[1]
    senders[sender] = senders.get(sender,0) + 1

tsenders = senders.items()
frequent_sender = None
frequent_count = None

for name, count in tsenders:
    if frequent_sender == None or count > frequent_count:
        frequent_sender = name
        frequent_count = count

print(frequent_sender, frequent_count)