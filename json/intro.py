import json

data= {
    'name':'Ranjeet',
    'age':21,
    'city':'kanpur'
}

res=json.dumps(data)  #python object/dict to json formatted string
print(res)
print(type(res))

print()

import json

str_data = '{"name": "Ranjeet", "age": 21, "city": "Kanpur"}'
result = json.loads(str_data)  # JSON string -> Python dict

print(result)
print(result['name'])
print(type(result))

