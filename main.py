# Phần 1: Báo cáo phân tích
# Trình bày ngắn gọn các nội dung sau:
#
# Input của bài toán là gì?
# Input của bài toán là list students

# Output mong muốn là gì?
# Trả về một danh sách các sinh viên đang học mang status là active

# Điều kiện nào dùng để xác định sinh viên đang học?
# Điều kiện dùng để xác định sinh viên đang học là điều kiện status == "active"
#
# Các bước xử lý API GET /students/active.
# B1: Tạo hàm lấy sinh viên theo phương thức get
# B2: Trong hàm dùng vòng for để lặp qua danh sách students
# B3: Dùng câu lệnh điều kiện if kiểm tra trạng thái
# B4: Nếu là active thì thêm vào một mảng trả về còn không thì trả về thông báo không có học sinh nào đang học

# Phần 2: Triển khai code
# Yêu cầu:
#
# Tạo API bằng FastAPI.
# Chỉ sử dụng method GET.
# Endpoint đúng là /students/active.
# Không dùng path parameter, query parameter,  request body
# Code có xử lý trường hợp không có sinh viên đang học.
from fastapi import FastAPI

students = [
    {"id": 1, "name": "An", "status": "pending"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "pending"},
    {"id": 4, "name": "Dung", "status": "pending"},
]

app = FastAPI()


@app.get("/student/active")
def get_student_active():
    student_active = []
    is_found = False
    for i in range(len(students)):
        if students[i]["status"] == "active":
            student_active.append(students[i])
            is_found = True

    if is_found:
        return {"message": "Danh sách sinh viên đang học", "data": student_active}

    return {"message": "Không có sinh viên đang học", "data": []}
