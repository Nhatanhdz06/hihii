
danh_sach_sv = [
    {"name":"Nguyễn Văn An ", "GPA":1.9},
    {"name":"Nguyễn Văn Ah ", "GPA":3.9},
    {"name":"Nguyễn Văn Ak ", "GPA":2.9}
]

filter_sv = list(filter(lambda danhsach_sv: danhsach_sv["GPA"]>=2.5, danh_sach_sv))
print(filter_sv)