class SinhVien:
    def __init__(self, student_id: int, name: str, sex: str, major: str, diem_tb: float):
        self._id = student_id
        self._name = name
        self._sex = sex
        self._major = major
        self._diemTB = diem_tb
        self._hocLuc = ''

    def __repr__(self) -> str:
        return (
            f'SinhVien(id={self._id}, name={self._name!r}, sex={self._sex!r}, '
            f'major={self._major!r}, diemTB={self._diemTB}, hocLuc={self._hocLuc!r})'
        )
