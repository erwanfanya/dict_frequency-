my_dict = {"a": 2, "b": 3, "c": 2, "d": 5, "e": 2}

value_to_check = 2
frequency = list(my_dict.values()).count(value_to_check)

print("Frequency:", frequency)