#Create dictionary

person = {
'first_name': 'Dorothy',
'last_name': 'Shalom',
'age': 10

}

#Constructor
person2 = dict(first_name ='Julia', last_name = 'Mary', age = 25)

print(person, type(person))
print(person2, type(person2))
print(person['first_name'])
print(person2.get('last_name'))

#Add key value
person['phone'] = '0700000000'

print(person)

#Get dictionary keys
print(person.keys())

#Get dictionary items
print(person.items())

#Copy dictionary
person2 = person.copy()
person2['City'] = 'Nairobi'
print(person2)

#Remove item from dictionary
del(person['age'])
person.pop('phone')

print(person)

#Clear dictionary
person.clear()

print(person)

#Get dictionary length
print(len(person2))

print(person2)