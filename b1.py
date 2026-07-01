from fastapi import FastAPI, HTTPException, Query
from typing import Optional
app=FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.post("/courses")
def add_course(course: dict):
    for c in courses:
        if c["id"] == course["id"]:
            raise HTTPException(status_code=400, detail="ID đã tồn tại")
        if c["code"] == course["code"]:
            raise HTTPException(status_code=400, detail="Mã khóa học đã tồn tại")

    courses.append(course)
    return {
        "message": "Thêm khóa học thành công",
        "data": course
    }



@app.get("/courses")
def get_courses(
    keyword: Optional[str] = Query(None),
    min_fee: Optional[int] = Query(None),
    max_fee: Optional[int] = Query(None)
):
    result = courses

    if keyword:
        result = [
            c for c in result
            if keyword.lower() in c["name"].lower()
            or keyword.lower() in c["code"].lower()
        ]

    if min_fee is not None:
        result = [c for c in result if c["fee"] >= min_fee]

    if max_fee is not None:
        result = [c for c in result if c["fee"] <= max_fee]

    return result



@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return c

    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")



@app.put("/courses/{course_id}")
def update_course(course_id: int, new_course: dict):
    for index, c in enumerate(courses):
        if c["id"] == course_id:
            new_course["id"] = course_id
            courses[index] = new_course
            return {
                "message": "Cập nhật thành công",
                "data": new_course
            }

    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")



@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for index, c in enumerate(courses):
        if c["id"] == course_id:
            deleted = courses.pop(index)
            return {
                "message": "Xóa thành công",
                "data": deleted
            }

    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")