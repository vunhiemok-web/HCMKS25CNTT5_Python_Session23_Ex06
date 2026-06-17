from datetime import datetime, timedelta

def parse_time(time_str):
    """Chuyển HH:MM thành datetime object"""
    try:
        return datetime.strptime(time_str, "%H:%M")
    except ValueError:
        return None


def evaluate_flex_time(attendance_book):
    """Đánh giá vi phạm theo luật Flex-time"""
    print("\n--- ĐÁNH GIÁ VI PHẠM FLEX-TIME ---")
    if not attendance_book:
        print("Chưa có dữ liệu.")
        return
    
    standard_work_hours = timedelta(hours=9)
    max_late = timedelta(minutes=90)  # 10:00
    
    for emp in attendance_book:
        if emp["times"][1] is None:
            print(f"{emp['id']} - Đang làm việc, chưa đánh giá.")
            continue
        
        clock_in_dt = parse_time(emp["times"][0])
        clock_out_dt = parse_time(emp["times"][1])
        
        if not clock_in_dt or not clock_out_dt:
            print(f"{emp['id']} - Dữ liệu giờ không hợp lệ.")
            continue
        
        # Vi phạm đến muộn quá 90 phút
        standard_start = parse_time("08:30")
        if clock_in_dt > standard_start + max_late:
            print(f"{emp['id']} - Vi phạm: Đến muộn quá 90 phút.")
            continue
        
        # Tính thời gian làm việc
        work_duration = clock_out_dt - clock_in_dt
        
        if work_duration < standard_work_hours:
            print(f"{emp['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng.")
        else:
            print(f"{emp['id']} - Hợp lệ: Hoàn thành ca làm việc.")