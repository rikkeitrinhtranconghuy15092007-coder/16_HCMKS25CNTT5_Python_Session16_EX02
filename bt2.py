# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án - PHẢI GIỮ NGUYÊN)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]


def update_prescription(old_prescription):
    """
    Cập nhật đơn thuốc cho ngày mới mà không làm thay đổi lịch sử đơn thuốc hôm qua.
    """
    # Tạo bản sao độc lập của list (sửa lỗi tham chiếu bộ nhớ)
    new_prescription = old_prescription[:]        # Cách 1: Sử dụng slice
    
    # Sửa tên thuốc Panadol thành Paracetamol (phải gán lại giá trị)
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    # Thêm thuốc mới vào đơn thuốc hôm nay
    new_prescription.append("Oresol")
    
    return new_prescription


# ====================== CHẠY CHƯƠNG TRÌNH ======================
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)