from hrm_package.attendance_logic import clock_in, clock_out
from hrm_package.ui_display import display_records
from hrm_package.time_calc import evaluate_flex_time

def main():
    print("=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===")
    
    # Mock Data
    attendance_book = [
        {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
        {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)},
        {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
    ]
    
    while True:
        print("\n1. Xem bảng chấm công ngày")
        print("2. Chấm công Vào (Clock-in)")
        print("3. Chấm công Ra (Clock-out)")
        print("4. Đánh giá vi phạm")
        print("5. Thoát chương trình")
        print("=" * 50)
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_records(attendance_book)
        elif choice == "2":
            clock_in(attendance_book)
        elif choice == "3":
            clock_out(attendance_book)
        elif choice == "4":
            evaluate_flex_time(attendance_book)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống chấm công!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn 1-5.")

if __name__ == "__main__":
    main()