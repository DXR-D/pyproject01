import json
with open('DATA.json','r',encoding='utf-8') as f:
    DATA = json.load(f)

    print("结果；",DATA)
    print("类型:",type(DATA))

    
