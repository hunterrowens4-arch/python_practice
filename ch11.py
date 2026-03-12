import re

# get file
fh = input('What is the filename?\n>> ')
if len(fh) < 1:
    fh = 'files/ch11_actualdata.txt'

#get list of integers
with open(fh, 'r') as file:
    file_text = file.read()

integers = re.findall('[0-9]+', file_text)

# get sum
total = 0
for num in integers:
    total += int(num)

# print integers + count
print(total, len(integers))