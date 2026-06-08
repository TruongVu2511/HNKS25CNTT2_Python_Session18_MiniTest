list_cau_thu = [
    {
        "id" : "CT007",
        "name" : "Nguyen Quang Hai",
        "tran_td" : 10,
        "goal" : 5,
        "duong_kien_tao" : 4,
        "diem_hieu_suat" : 33,
        "phong_do" : "Trụ cột đội bóng"
    }
]

def display_cau_thu(cau_thu):
    if len(list_cau_thu) == 0:
        print("Danh sách cầu thủ hiện đang trống")
    else :
        print("Danh sách cầu thủ hiện tại :")
        for i in cau_thu:
            print(f"Mã CT : {i["id"]} | Họ tên : {i["name"]} | Số trận : {i["tran_td"]} | Bàn thắng : {i["goal"]} | Kiến tạo : {i["duong_kien_tao"]} | Điểm hiệu suất : {i["diem_hieu_suat"]} | Phân loại phong độ : {i["phong_do"]}")

def  add_cau_thu(cau_thu):
    while True:
        new_id = input("Nhập mã cầu thủ mới : ")
        if not new_id :
            print("Mã cầu thủ không được để trống")
            continue
        for i in cau_thu:
            if new_id in i["id"]:
                print("Mã cầu thủ đã tồn tại")
                continue
            break
        break
    while True:
        new_name = input("Nhập họ tên : ")
        if not new_name :
            print("Họ tên không được để trống")
            continue
        break
    
    while True :
        new_tran = int(input("Nhập số trận : "))
        if new_tran < 0 or new_tran > 50:
            print("Số trận phải nằm trong khoảng từ 0 đến 50")
            continue
        break
    
    while True:
        new_ban_thang = int(input("Nhập số bàn thắng : "))
        if new_ban_thang < 0:
            print("Không hợp lệ")
            continue
        break
    
    while True:
        new_kien_tao = int(input("Nhập số kiến tạo : "))
        if new_kien_tao < 0:
            print("Không hợp lệ")
            continue
        break

    new_hieu_suat = (new_tran*1) + (new_ban_thang*3) + (new_kien_tao*2)
    if new_hieu_suat < 15:
        status = "Cần thanh lý / Cho mượn"
    elif new_hieu_suat >= 15 and new_hieu_suat < 30 :
        status = "Dự bị chiến lược"
    elif new_hieu_suat >= 30 and new_hieu_suat < 50:
        status = "Trụ cột đội bóng"
    else :
        status = "Ngôi sao đẳng cấp"
    
    new_cau_thu ={
        "id" : new_id,
        "name" : new_name,
        "tran_td" : new_tran,
        "goal" : new_ban_thang,
        "duong_kien_tao" : new_kien_tao,
        "diem_hieu_suat" : new_hieu_suat,
        "phong_do" : status
    }
    list_cau_thu.append(new_cau_thu)
    print(list_cau_thu)
    
def delete_cau_thu(cau_thu):
    delete_id = input("Nhập id cầu thủ muốn xóa : ")
    for index,i in enumerate(cau_thu) :
        if delete_id in i["id"]:
            question = input("Bạn có chắc muốn xóa cầu thủ này khỏi danh sách không? (Y/N)  ").upper()          
            if question == "Y":
                list_cau_thu.pop(index)
                print("Danh sách cầu thủ sau khi xóa :")
                print(list_cau_thu)
            else : 
                break
        else :
            print("Không tìm thấy cầu thủ")
            break
def update_cau_thu(cau_thu):
    update_id = input("Nhập mã cầu thủ cần cập nhật : ")
    for i in cau_thu:
        if update_id in i["id"]:
            while True :
                new_tran = int(input("Nhập số trận : "))
                if new_tran < 0 or new_tran > 50:
                    print("Số trận phải nằm trong khoảng từ 0 đến 50")
                    continue
                break
        
            while True:
                new_ban_thang = int(input("Nhập số bàn thắng : "))
                if new_ban_thang < 0:
                    print("Không hợp lệ")
                    continue
                break
            
            while True:
                new_kien_tao = int(input("Nhập số kiến tạo : "))
                if new_kien_tao < 0:
                    print("Không hợp lệ")
                    continue
                break 
            
            new_hieu_suat = (new_tran*1) + (new_ban_thang*3) + (new_kien_tao*2)
            if new_hieu_suat < 15:
                status = "Cần thanh lý / Cho mượn"
            elif new_hieu_suat >= 15 and new_hieu_suat < 30 :
                status = "Dự bị chiến lược"
            elif new_hieu_suat >= 30 and new_hieu_suat < 50:
                status = "Trụ cột đội bóng"
            else :
                status = "Ngôi sao đẳng cấp"
                
            i["tran_td"] = new_tran
            i["goal"] = new_ban_thang
            i["duong_kien_tao"] = new_kien_tao
            i["diem_hieu_suat"] = new_hieu_suat
            i["phong_do"] = status
            
            print(list_cau_thu)
        else :
            print("Không tìm thấy cầu thủ")
            break
def main():
    while True :
        choice = input("""
        --- MENU ---
        1.Hiển thị danh sách cầu thủ
        2.Tiếp nhận cầu thủ mới
        3.Cập nhật thông tin và chỉ số
        4.Xóa cầu thủ (Thanh lý hợp đồng)
        5.Tìm kiếm cầu thủ
        6.Thống kê phân loại phong độ
        7.Thoát chương trình 
        Mời bạn nhập lựa chọn : """)

        if not choice.isdigit() :
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")
            continue
        choose = int(choice)
        match choose :
            case 1:
                display_cau_thu(list_cau_thu)
            case 2:
                add_cau_thu(list_cau_thu)
            case 3:
                update_cau_thu(list_cau_thu)
            case 4:
                delete_cau_thu(list_cau_thu)
            case 7:
                print("Thoát chương trình")
                break
            case _:
                print("Không hợp lệ, vui lòng nhập lại từ 1-8")
                break
                
main()