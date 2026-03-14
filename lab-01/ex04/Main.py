from QuanLySinhVien import QuanLySinhVien


def print_menu():
    print('\nCHUONG TRINH QUAN LY SINH VIEN')
    print('MENU')
    print('1. Thêm sinh viên.')
    print('2. Cập nhật thông tin sinh viên bởi ID.')
    print('3. Xóa sinh viên bởi ID.')
    print('4. Tìm kiếm sinh viên theo tên.')
    print('5. Sắp xếp sinh viên theo điểm TB.')
    print('6. Sắp xếp sinh viên theo tên.')
    print('7. Hiển thị danh sách sinh viên.')
    print('0. Thoát')



def main():
    qlsv = QuanLySinhVien()
    while True:
        print_menu()
        try:
            key = int(input('Nhập tùy chọn: '))
        except ValueError:
            print('Vui lòng nhập số nguyên hợp lệ.')
            continue

        if key == 1:
            print('\n1. Thêm sinh viên.')
            qlsv.nhapSinhVien()
            print('\nThêm sinh viên thành công!')
        elif key == 2:
            if qlsv.soLuongSinhVien() > 0:
                print('\n2. Cập nhật thông tin sinh viên.')
                student_id = int(input('Nhập ID: '))
                if qlsv.updateSinhVien(student_id):
                    print('Cập nhật sinh viên thành công!')
                else:
                    print('Sinh viên có ID = {} không tồn tại.'.format(student_id))
            else:
                print('\nDanh sách sinh viên trống!')
        elif key == 3:
            if qlsv.soLuongSinhVien() > 0:
                print('\n3. Xóa sinh viên.')
                student_id = int(input('Nhập ID: '))
                if qlsv.deleteByID(student_id):
                    print('\nSinh viên có id =', student_id, 'đã bị xóa.')
                else:
                    print('\nSinh viên có id =', student_id, 'không tồn tại.')
            else:
                print('\nDanh sách sinh viên trống!')
        elif key == 4:
            if qlsv.soLuongSinhVien() > 0:
                print('\n4. Tìm kiếm sinh viên theo tên.')
                name = input('Nhập tên để tìm kiếm: ')
                search_result = qlsv.findByName(name)
                qlsv.showSinhVien(search_result)
            else:
                print('\nDanh sách sinh viên trống!')
        elif key == 5:
            if qlsv.soLuongSinhVien() > 0:
                print('\n5. Sắp xếp sinh viên theo điểm trung bình (GPA).')
                qlsv.sortByDiemTB()
                qlsv.showSinhVien(qlsv.getListSinhVien())
            else:
                print('\nDanh sách sinh viên trống!')
        elif key == 6:
            if qlsv.soLuongSinhVien() > 0:
                print('\n6. Sắp xếp sinh viên theo tên.')
                qlsv.sortByName()
                qlsv.showSinhVien(qlsv.getListSinhVien())
            else:
                print('\nDanh sách sinh viên trống!')
        elif key == 7:
            if qlsv.soLuongSinhVien() > 0:
                print('\n7. Hiển thị danh sách sinh viên.')
                qlsv.showSinhVien(qlsv.getListSinhVien())
            else:
                print('\nDanh sách sinh viên trống!')
        elif key == 0:
            print('\nBạn đã chọn thoát chương trình!')
            break
        else:
            print('\nKhông có chức năng này!')
            print('Hãy chọn chức năng trong hộp menu.')


if __name__ == '__main__':
    main()
