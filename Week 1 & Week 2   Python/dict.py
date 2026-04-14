d = {'name':'Ali', 'age':25, 'city':'Lahore'}
print(d['name'])        
print(d.get('age'))      
d['email'] = 'a@b.com'   
del d['city']           

for key, val in d.items():
    print(key, ":", val)

# Dict comprehension
squares = {x: x**2 for x in range(1,6)}
print(squares)