test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}
print(test_dict)
value = input("Enter the value you want to check: ")
if value in test_dict:
    print("Frequency of", value, "is", test_dict[value])
else:
    print("Value not found in dictionary")
