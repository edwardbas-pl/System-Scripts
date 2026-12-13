#!/bin/python
import json

with open('sample.json', 'r') as file:
    data = json.load(file)

# print(json.dumps(data, indent=4))
for i in data:
    print(i+": "+data[i])
