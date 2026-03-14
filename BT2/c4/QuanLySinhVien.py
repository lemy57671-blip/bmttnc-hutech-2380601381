from SinhVien import SinhVien


class QuanLySinhVien:
    def __init__(self):
        self.listSinhVien = []

    def generateID(self):
        max_id = -1
        if self.soLuongSinhVien() > 0:
            max_id = self.listSinhVien[0]._id
            for sv in self.listSinhVien:
                if max_id < sv._id:
                    max_id = sv._id
        return max_id + 1

    def soLuongSinhVien(self):
        return len(self.listSinhVien)

    def xepLoaiHocLuc(self, sv: SinhVien):
        if sv._diemTB >= 8:
            sv._hocLuc = 'Gioi'
        elif sv._diemTB >= 6.5:
            sv._hocLuc = 'Kha'
        elif sv._diemTB >= 5:
            sv._hocLuc = 'Trung binh'
        else:
            sv._hocLuc = 'Yeu'

    def nhapSinhVien(self):
        sv_id = self.generateID()
        name = input('Nhập tên sinh viên: ')
        sex = input('Nhập giới tính sinh viên: ')
        major = input('Nhập chuyên ngành của sinh viên: ')
        diem_tb = float(input('Nhập điểm của sinh viên: '))
        sv = SinhVien(sv_id, name, sex, major, diem_tb)
        self.xepLoaiHocLuc(sv)
        self.listSinhVien.append(sv)

    def findByID(self, student_id):
        for sv in self.listSinhVien:
            if sv._id == student_id:
                return sv
        return None

    def updateSinhVien(self, student_id):
        sv = self.findByID(student_id)
        if sv is not None:
            name = input('Nhập tên sinh viên: ')
            sex = input('Nhập giới tính sinh viên: ')
            major = input('Nhập chuyên ngành của sinh viên: ')
            diem_tb = float(input('Nhập điểm của sinh viên: '))
            sv._name = name
            sv._sex = sex
            sv._major = major
            sv._diemTB = diem_tb
            self.xepLoaiHocLuc(sv)
            return True
        return False

    def deleteByID(self, student_id):
        sv = self.findByID(student_id)
        if sv is not None:
            self.listSinhVien.remove(sv)
            return True
        return False

    def findByName(self, keyword):
        list_sv = []
        for sv in self.listSinhVien:
            if keyword.upper() in sv._name.upper():
                list_sv.append(sv)
        return list_sv

    def sortByID(self):
        self.listSinhVien.sort(key=lambda x: x._id)

    def sortByName(self):
        self.listSinhVien.sort(key=lambda x: x._name)

    def sortByDiemTB(self):
        self.listSinhVien.sort(key=lambda x: x._diemTB)

    def showSinhVien(self, list_sv):
        print('{:<8} {:<18} {:<8} {:<18} {:<8} {:<12}'.format(
            'ID', 'Name', 'Sex', 'Major', 'Diem TB', 'Hoc Luc'
        ))
        if len(list_sv) > 0:
            for sv in list_sv:
                print('{:<8} {:<18} {:<8} {:<18} {:<8} {:<12}'.format(
                    sv._id, sv._name, sv._sex, sv._major, sv._diemTB, sv._hocLuc
                ))
        print('\n')

    def getListSinhVien(self):
        return self.listSinhVien
