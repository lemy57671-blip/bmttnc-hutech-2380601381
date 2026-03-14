def sap_xep_theo_gia_tri(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: item[1]))

my_dict = {'a': 3, 'b': 1, 'c': 2}
print('Dictionary sau khi sắp xếp theo value:', sap_xep_theo_gia_tri(my_dict))
