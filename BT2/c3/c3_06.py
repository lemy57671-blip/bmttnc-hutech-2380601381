def xoa_phan_tu(dictionary, key):
    if key in dictionary:
        del dictionary[key]
        return True
    return False

my_dict = {'a': 1, 'b': 2, 'c': 3}
key_to_delete = input('Nhập key cần xóa: ')
result = xoa_phan_tu(my_dict, key_to_delete)
if result:
    print('Phần tử đã được xóa từ Dictionary:', my_dict)
else:
    print('Key không tồn tại trong Dictionary.')
