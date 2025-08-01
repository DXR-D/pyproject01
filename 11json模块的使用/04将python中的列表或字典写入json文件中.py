import json

data = [11,22,33,44,55]

with open('item.json','w',encoding='utf-8') as f:

     json.dump(data,f)
