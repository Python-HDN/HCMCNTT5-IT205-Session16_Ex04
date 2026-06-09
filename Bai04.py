import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def clean_input_string(text):
    return " ".join(text.replace("-", " ").strip().split())

def find_record_index(records, patient_id):
    target_id = patient_id.strip().upper()
    for index, record in enumerate(records):
        if record.startswith(target_id + "-"):
            return index
    return -1

def validate_birth_year(year_str):
    if not year_str.isdigit():
        return False
    year = int(year_str)
    current_year = datetime.datetime.now().year
    return 1900 <= year <= current_year

def display_records(records):
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        print("--------------------------------------------------------------------------")
        return

    for index, record in enumerate(records, start=1):
        parts = record.split("-")
        patient_id, name, birth_year, diagnosis = parts[0], parts[1], parts[2], parts[3]
        print(f"{index}. [{patient_id}] {name:<18} | Năm sinh: {birth_year} | Chẩn đoán: {diagnosis}")
    print("--------------------------------------------------------------------------")

def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    raw_id = input("Nhập mã bệnh nhân: ")
    final_id = raw_id.strip().upper()
    if find_record_index(records, final_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    raw_name = input("Nhập tên bệnh nhân: ")
    final_name = clean_input_string(raw_name).title()

    raw_year = input("Nhập năm sinh: ")
    while not validate_birth_year(raw_year):
        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
        raw_year = input("Nhập năm sinh: ")
    final_year = raw_year.strip()

    raw_diagnosis = input("Nhập chẩn đoán: ")
    final_diagnosis = clean_input_string(raw_diagnosis).capitalize()

    new_record = "-".join([final_id, final_name, final_year, final_diagnosis])
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")

def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    index = find_record_index(records, raw_id)
    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {raw_id.strip().upper()}!")
        return

    parts = records[index].split("-")
    print(f"\nTÌm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    
    raw_diagnosis = input("Nhập chẩn đoán mới: ")
    final_diagnosis = clean_input_string(raw_diagnosis).capitalize()

    parts[3] = final_diagnosis
    records[index] = "-".join(parts)
    print("\nCập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.datetime.now().year
    children = 0
    adults = 0
    elderly = 0

    for record in records:
        parts = record.split("-")
        age = current_year - int(parts[2])
        if age < 16:
            children += 1
        elif 16 <= age <= 60:
            adults += 1
        else:
            elderly += 1

    print(f"Trẻ em: {children} bệnh nhân")
    print(f"Trưởng thành: {adults} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("================================================== ")
        
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()