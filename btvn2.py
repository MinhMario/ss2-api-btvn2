from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_all_students():
    return students

# 1. Endpoint hiện tại là gì?

# GET /student
# 2. Vì sao GET /students bị 404?

# Vì code chỉ định nghĩa /student, không có /students → FastAPI không tìm thấy.
# 3. Vì sao /student chưa phù hợp?

# /student là số ít, yêu cầu lấy danh sách thì phải dùng số nhiều /students.
# 4. Vì sao return students[0] chưa đúng?

# students[0] chỉ trả về mỗi An (phần tử đầu tiên), không phải cả 3 sinh viên.
# 5. Endpoint đúng nên là?

# GET /students