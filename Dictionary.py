my_dict = {}

my_dict = {1: 'apple', 2: 'banana', 3: 'orange'}

my_dict = {'name': 'Shaheer', 1:[2,3,4]}

my_dict = {'name' : 'Shaheer', 'age' : 13}

print(my_dict)
print(my_dict['name'])

my_dict['age'] = 13
print(my_dict)

my_dict['address'] = 'Washington DC'
print(my_dict)

my_dict.pop('age')
print(my_dict)

print("Address:", my_dict.get('address'))

my_dict.clear()
print(my_dict)