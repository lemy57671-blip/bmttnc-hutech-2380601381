def kiem_tra_key(dictionary, key):
    return key in dictionary

my_dict = {'a': 1, 'b': 2, 'c': 3}
key_to_check = input('Nhập key cần kiểm tra: ')
if kiem_tra_key(my_dict, key_to_check):
    print(f'Key "{key_to_check}" tồn tại trong Dictionary.')
else:
    print(f'Key "{key_to_check}" không tồn tại trong Dictionary.')
