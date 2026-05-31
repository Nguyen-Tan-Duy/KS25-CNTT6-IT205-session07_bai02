# (1): phân tích lỗi:
# trong đoạn code bạn dùng .strip() nhưng không gán lại cho transaction nên biến transaction vẫn lưu giá trị cũ
# các dòng tên học viên, mã khóa học, tiền, trạng thái đang cách nhau bới dấu | nhưng code đang .split('-') nên biến vẫn chưa tách chuỗi.
# các việc trên không lỗi cú pháp hay cấu trúc lệnh và vẫn chạy nhưng nếu người viết không nhận ra thì hậu quả khó lường,
# việc chuỗi không tách ra được làm cho các hàm phía sau không thao tác cũng bị sai, thay vì biến lấy các vị trí là vị trí của từng phần tử của các biến trong list nhưng chưa tách nên chỉ là lấy kí tự ra thôi.
# sau khi tách xong cũng phải strip lại thêm lần nữa vì mình tách '|' nhưng phía trước và sau dấu này còn khoảng trống của dấu cách.
# cần phải chuyển amount từ chuỗi sang số vì sau này có thể tính toán và sử dụng lại

# (2): sửa lỗi
transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

parts = transaction.strip().split('|')

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount = parts[2].strip()
status = parts[3].strip().upper()

print('Học viên:', student_name)
print('Khóa học:', course_code)
print('Số tiền:', amount,'VND')
print('Trạng thái:', status)