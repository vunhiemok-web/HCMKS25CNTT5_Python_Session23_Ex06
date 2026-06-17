def find_employee(attendance_book, emp_id):
    """Tìm nhân viên theo ID"""
    for idx, emp in enumerate(attendance_book):
        if emp["id"].upper() == emp_id.strip().upper():
            return idx
    return -1


def clock_in(attendance_book):
    """Chấm công vào"""
    emp_id = input("Nhập mã nhân viên: ").strip()
    
    if find_employee(attendance_book, emp_id) != -1:
        print(f"Nhân viên {emp_id} đã tồn tại trong hệ thống!")
        return
    
    name = input("Nhập tên nhân viên: ").strip()
    clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()
    
    # Kiểm tra định dạng giờ đơn giản
    if len(clock_in_time) != 5 or clock_in_time[2] != ':':
        print("Định dạng giờ không hợp lệ! Vui lòng nhập HH:MM")
        return
    
    new_record = {
        "id": emp_id.upper(),
        "name": name,
        "times": (clock_in_time, None)
    }
    
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {clock_in_time}!")


def clock_out(attendance_book):
    """Chấm công ra - Sử dụng Tuple immutable"""
    emp_id = input("Nhập mã nhân viên: ").strip()
    idx = find_employee(attendance_book, emp_id)
    
    if idx == -1:
        print("Không tìm thấy nhân viên!")
        return
    
    employee = attendance_book[idx]
    
    if employee["times"][1] is not None:
        print(f"Nhân viên {emp_id} đã chấm công ra rồi!")
        return
    
    clock_out_time = input("Nhập giờ ra (HH:MM): ").strip()
    
    # Tạo Tuple mới và ghi đè (immutable)
    old_clock_in = employee["times"][0]
    employee["times"] = (old_clock_in, clock_out_time)
    
    print(f"Thành công: {emp_id} đã chấm công ra lúc {clock_out_time}!")