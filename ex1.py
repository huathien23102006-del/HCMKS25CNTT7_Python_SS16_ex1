"""
    Câu 1: Tại sao raw_diagnosis.strip() và raw_diagnosis.title() không làm thay đổi giá trị của raw_diagnosis?

    Trong Python, String là kiểu dữ liệu bất biến (Immutable). Điều này có nghĩa là sau khi một chuỗi được tạo ra, nội dung của nó không thể bị thay đổi trực tiếp.

    Các phương thức như:

    strip()
    title()
    upper()
    lower()

    không chỉnh sửa chuỗi gốc mà trả về một chuỗi mới.

    Ví dụ:

    name = "  hello world  "
    name.strip()

    print(name)

    Kết quả:

    "  hello world  "

    Chuỗi vẫn giữ nguyên vì kết quả trả về của strip() không được lưu lại.

    Câu 2: Cần sửa cú pháp gán biến như thế nào?

    Phải gán lại giá trị trả về cho biến:

    raw_diagnosis = raw_diagnosis.strip()
    raw_diagnosis = raw_diagnosis.title()

    Hoặc viết gọn:

    raw_diagnosis = raw_diagnosis.strip().title()

    Ví dụ:

    raw_diagnosis = "  viEm phE QUan  "
    raw_diagnosis = raw_diagnosis.strip().title()

    print(raw_diagnosis)

    Kết quả:

    Viem Phe Quan
    Câu 3: extend() hoạt động như thế nào khi nhận một String?

    extend() thêm từng phần tử của iterable vào list.

    Chuỗi (str) cũng là một iterable gồm các ký tự.

    Ví dụ:

    data = ["A"]

    data.extend("ABC")

    print(data)

    Kết quả:

    ['A', 'A', 'B', 'C']

    Python hiểu:

    "ABC"

    là:

    ['A', 'B', 'C']

    Do đó đoạn code:

    current_list.extend(raw_diagnosis)

    sẽ thêm từng ký tự:

    'v'
    'i'
    'E'
    'm'
    ' '
    'p'
    'h'
    'E'
    ...

    vào danh sách.

    Đó là lý do xuất hiện các ký tự rời rạc trong hồ sơ bệnh án.

    Câu 4: Cần thay extend() bằng phương thức nào?

    Để thêm nguyên vẹn một chuỗi như một phần tử duy nhất của list, dùng:

    append()

    Ví dụ:

    data = ["Sốt Xuất Huyết"]

    data.append("Viem Phe Quan")

    print(data)

    Kết quả:

    ['Sốt Xuất Huyết', 'Viem Phe Quan']
"""

# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]


# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa tên bệnh
    raw_diagnosis = raw_diagnosis.strip().title()

    # Thêm nguyên vẹn chuỗi vào danh sách
    current_list.append(raw_diagnosis)

    return current_list


# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(
    new_diagnosis,
    patient_diagnoses
)

print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)