def hop_nhat_dictionary(dict1, dict2):
    result = dict1.copy()
    result.update(dict2)
    return result

dict_1 = {'a': 1, 'b': 2}
dict_2 = {'c': 3, 'd': 4}
print('Dictionary sau khi hợp nhất:', hop_nhat_dictionary(dict_1, dict_2))
