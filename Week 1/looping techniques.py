names = ['Ali','Sara','Umar']
scores = [85, 92, 78]
for name, score in zip(names, scores):
    print(name, score)

# dict items
d = {'a': 1, 'b': 2}
for k, v in d.items():
    print(k, v)

# reversed
for i in reversed(range(5)):
    print(i)