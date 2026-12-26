import json

data={
    'name':'Ranjeet',
    'roll_no':102,
    'skill':['psychology','technology','mathematices','discipline'],
    'age':21,
    'is_active':True
}

with open("data.json","w") as file:  #write in file
    json.dump(data,file)
    

with open("data.json","r") as file:  #read in file
    read_data=json.load(file)  
print(read_data)  
print(read_data['skill'])  