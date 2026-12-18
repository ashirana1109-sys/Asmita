import json

# python dict to json

data={
    "name":"Asmita Rana",
    "age":20,
    "marks":[67,34,55]
}
print(type(data))

json_string=json.dumps(data)
print(type(json_string))


# json to dic 

# json_data='{"name":"Asmita","id":12}'
# print(type(json_data))


# string to dic

# python_obj=json.loads(json_data)
# print(type(python_obj))


