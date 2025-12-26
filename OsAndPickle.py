import os
print(os.getcwd())

import json
x = '{"nama":"pickle", "umur":32, "kota":"new york"}'

y = json.loads(x)

print(y)
print(y["umur"])

# pickle stuffs

import pickle
# dump
dict_example = {1: "6", 2: "2", 3: "f"}
pickle_output = open("pickle_ex.pickle", "wb")
pickle.dump(dict_example, pickle_output)
pickle_output.close()

# load
pickle_input = open("pickle_ex.pickle", "rb")
example_dict = pickle.load(pickle_input)
pickle_output.close()

print(example_dict)