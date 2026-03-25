import urllib.request
import xml.etree.ElementTree as ET

url = input('What is the url?\n>> ')
if len(url) == 0:
    url = 'http://py4e-data.dr-chuck.net/comments_2371285.xml'

page = urllib.request.urlopen(url)
data = page.read()
tree = ET.fromstring(data)

counts = tree.findall('.//count')
nums = list()
for item in counts:
    nums.append(int(item.text))

print(f'Sum: {sum(nums)}')