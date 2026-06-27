from fastapi import FastAPI 

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return {"Danh sách sinh viên ":  students}

'''
- Trace luồng xử lý khi gọi /getStudents: phía client gửi 1 yêu cầu đến getStudents, khi đó API sẽ gọi hàm get_students, sau đó hàm ép list students thành chuỗi, sau đó FastAPI tự động bọc nó thành JSON 
- Giải thích vì sao FastAPI không nên trả về string trong API JSON: do tránh mát cấu trúc dữ liệu để cso thể dễ dàng đọc lại data 
- Chỉ ra lỗi trong thiết kế REST endpoint (naming convention): sd động từ trong URL

'''

