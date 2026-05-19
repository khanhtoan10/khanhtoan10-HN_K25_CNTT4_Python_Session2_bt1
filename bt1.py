print("--- HỆ THỐNG PHÂN LOẠI CẤP CỨU ---")

try:
    heart_rate = int(input("Nhập chỉ số nhịp tim của bệnh nhân (bpm): "))
except ValueError:
    print("Định dạng dữ liệu nhập vào không hợp lệ.")
    exit()

if heart_rate > 120:
    print("Ưu tiên: đỏ - Tình trạng nguy kịch! Cần xử lý khẩn cấp ngay lập tức.")
elif heart_rate > 100:
    print("Ưu tiên: vàng - Bất thường. Cần theo dõi sát sao.")
elif heart_rate < 60:
    print("Ưu tiên: xanh dương - Nhịp tim chậm. Yêu cầu siêu âm.")
else:
    print("Ưu tiên: xanh lá - Ổn định. Vui lòng chờ tại sảnh.")

print("Quá trình phân loại hoàn tất.")