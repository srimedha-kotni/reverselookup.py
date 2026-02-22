dct = {'n1': 'yojith', 'n2': 'rishi', 'n3': 'charani'}
value_to_find = 'rishi'
for key, value in dct.items():
    if value == value_to_find:
        print("Key found:", key)
        break
else:
    print("Value not found")