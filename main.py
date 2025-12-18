from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, database

app = FastAPI()

# Tạo bảng trong database khi khởi động
models.Base.metadata.create_all(bind=database.engine)

# Hàm hỗ trợ kết nối DB
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students/")
def add_student(name: str, age: int, grade: str, db: Session = Depends(get_db)):
    new_student = models.StudentModel(name=name, age=age, grade=grade)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return {"message": "Đã lưu vào Database", "student": new_student}

@app.get("/students/")
def list_students(db: Session = Depends(get_db)):
    return db.query(models.StudentModel).all()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)