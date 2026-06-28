from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# ========================= PHÂN TÍCH LỖI =========================
# Endpoint ban đầu:
# @app.get("/student")
#
# 1. Endpoint hiện tại là "/student".
#
# 2. Khi gọi GET /students sẽ bị lỗi 404 Not Found vì trong
#    chương trình không tồn tại endpoint "/students", FastAPI
#    chỉ tìm thấy endpoint "/student".
#
# 3. Endpoint "/student" chưa phù hợp vì đây là danh từ số ít,
#    thường dùng để lấy thông tin của một sinh viên. Theo yêu
#    cầu lấy danh sách sinh viên, endpoint nên là "/students".
#
# 4. Dòng:
#       return students[0]
#    chỉ trả về sinh viên đầu tiên trong danh sách, không đáp
#    ứng yêu cầu trả về toàn bộ danh sách sinh viên.
#
# 5. API đúng theo yêu cầu khách hàng nên có đường dẫn:
#       /students
# ================================================================

@app.get("/students")
def get_students():
    # Trả về toàn bộ danh sách sinh viên.
    # FastAPI tự động chuyển List Python thành JSON Array.
    return students