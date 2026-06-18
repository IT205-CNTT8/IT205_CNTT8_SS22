devices = [

    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': '                                                                                                                                  '}

]



def show_devices(device_list):
    header = f"{'id':<10} | {'loacation':<20} | {'old_index':<10} | {'new_index':<10} | {'status':<10} | "

    if len(device_list) == 0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        print("    ================= DANH SÁCH THIẾT BỊ GIÁM SÁT =================")
        print("-"*len(header))
        print(f"{"STT":<4} | {'ID':<5} | {'Vị trí phân xưởng':<20} | {'Chỉ số cũ':<10} | {'Chỉ số mới':<10} | {'Trạng thái':<10} | ")
        print("-"*len(header))

        for idx,device in enumerate (device_list):
            print(f"{idx:<4} | {device['id']:<5} | {device['location']:<20} | {device['old_index']:<10} | {device['new_index']:<10} | {device['status']:<10} | ")


def update_index(device_list):
    print("----- CẬP NHẬT CHỈ SỐ ĐIỆN ------")
    device_id_input = input("Nhập mã thiết bị: ")
    
    found = False

    for device in device_list :
        if device['id'] == device_id_input:
            found = True
            device_old_index_input = input("Nhập chỉ số cũ: ")
            device_new_index_input = input("Nhập chỉ số mới: ")
            device['old_index'] = int(device_old_index_input)
            device['new_index'] = int(device_new_index_input)
            
    if not found:
        print("Mã thiết bị này không tồn tại trong danh sách hệ thống")
    show_devices(devices)

import logging
logging.basicConfig(
    filename= 'smart_energy_motion.log',
    filemode= 'a',
    level= logging.INFO ,
    format='%(asctime)s - %(levelname)s : %(message)s' ,
    datefmt= '%Y-%m-%d %H:%M:%S',
    encoding= 'utf-8'
)

def warning(device_list):
    print("----- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO -----")

    device_id_input = input("Nhập mã thiết bị: ")

    found = False

    for device in device_list:

        if device['id'] == device_id_input:

            found = True

            usage = device['new_index'] - device['old_index']

            print(
                f"Tìm thấy thiết bị tại: {device['location']} "
                f"(Lượng tiêu thụ: {usage} kWh)"
            )

            if usage < 0:
                print("Dữ liệu chỉ số không hợp lệ")
                break

            if usage > 5000:

                status = device.get("status", "UNKNOWN")

                if status.upper() == "OVERLAND":

                    print(
                        "Thao tác bị huỷ, thiết bị này đã được kích hoạt "
                        "trạng thái OVERLAND từ trước!"
                    )

                else:

                    device['status'] = "OVERLAND"

                    print(
                        f"[CẢNH BÁO] Thiết bị {device['id']} "
                        "đã vượt ngưỡng tiêu thụ an toàn "
                        "chuyển sang OVERLAND"
                    )

                    logging.warning(
                        f"[CẢNH BÁO] Thiết bị {device['id']} "
                        "đã vượt ngưỡng tiêu thụ an toàn "
                        "chuyển sang OVERLAND"
                    )

            break

    if not found:
        print("Mã thiết bị này không tồn tại trong danh sách hệ thống")

def calculate_energy_cost(device_list):
    total_usage = 0

    for device in device_list:
        usage = device['new_index'] - device['old_index']
        total_usage += usage

    discount_rate = 0

    if total_usage >= 50000:
        discount_rate = 0.03

    total_cost = total_usage * 3000
    final_cost = total_cost * (1 - discount_rate)

    return (total_usage, discount_rate, final_cost)

def menu():
    while True:
        choice = input("""
    ====================================================
        SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN
    ====================================================
        1. Xem danh sách thiết bị giám sát
        2. Cập nhật chỉ số điện tiêu thụ (Check-in)
        3. Kích hoạt trạng thái cảnh báo quá tải
        4. Tính tổng lượng điện & Chi phí năng lượng
        5. Thoát chương trình
    ====================================================
    Mời chọn chức năng (1-5): """)
        if choice == "5":
            print("Thoát chương trình!!")
            break
        elif choice == "1":
            show_devices(devices)
        elif choice == "2":
            update_index(devices)
        elif choice == "3":
            warning(devices)
        elif choice == "4":
            total_usage, discount_rate, final_cost = calculate_energy_cost(devices)

            print("----- THỐNG KÊ CHI PHÍ NĂNG LƯỢNG -----")
            print(f"Tổng lượng điện tiêu thụ thực tế: {total_usage:,} kWh")
            print(f"Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount_rate * 100:.0f}%")
            print(f"Tổng chi phí năng lượng phải trả sau chiết khấu: {final_cost:,.0f} VND")
        else:
            print("Lựa chọn không hợp lệ")

menu()
