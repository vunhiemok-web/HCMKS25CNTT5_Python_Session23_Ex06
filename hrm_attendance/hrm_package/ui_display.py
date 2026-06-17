from tabulate import tabulate

def display_records(attendance_book):
    """Hiển thị bảng chấm công đẹp bằng tabulate"""
    if not attendance_book:
        print("Chưa có dữ liệu chấm công nào.")
        return
    
    table = []
    for record in attendance_book:
        clock_out_time = record["times"][1] if record["times"][1] else "[Đang làm việc]"
        table.append([
            record["id"],
            record["name"],
            record["times"][0],
            clock_out_time
        ])
    
    print("\n--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table, 
                   headers=["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"], 
                   tablefmt="grid"))
    print("-" * 60)