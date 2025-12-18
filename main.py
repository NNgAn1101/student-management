from pydantic import BaseModel
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware # Thêm dòng này để sửa lỗi NameError
from sqlalchemy.orm import Session
import models
import database

app = FastAPI()

class StudentCreate(BaseModel):
    name: str
    age: int
    grade: str

# --- Cấu hình CORS: Cho phép Frontend truy cập vào Backend ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cho phép tất cả các nguồn (cần thiết khi chạy index.html từ file)
    allow_credentials=True,
    allow_methods=["*"],  # Cho phép GET, POST, PUT, DELETE...
    allow_headers=["*"],
)

# Tạo bảng trong database khi khởi động (nếu chưa có)
models.Base.metadata.create_all(bind=database.engine)

# Hàm hỗ trợ kết nối DB
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# API Lấy danh sách sinh viên
@app.get("/students/")
def list_students(db: Session = Depends(get_db)):
    return db.query(models.StudentModel).all()

# API Thêm sinh viên mới
@app.post("/students/")
def add_student(student: StudentCreate, db: Session = Depends(get_db)):
    # Lấy dữ liệu từ object 'student' để lưu vào DB
    new_student = models.StudentModel(
        name=student.name, 
        age=student.age, 
        grade=student.grade
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return {"message": "Đã lưu vào Database", "student": new_student}

# Chạy server trực tiếp bằng lệnh: python main.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)