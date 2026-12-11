
from typing import List

from fastapi import APIRouter, status

from service.student_service import StudentService
from utils.schema import StudentCreate, StudentUpdate, StudentResponse

router = APIRouter(prefix="/students", tags=["Student"])


@router.get("", response_model=List[StudentResponse])
def get_all_students():
    return StudentService().get_students()

@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(payload: StudentCreate ):
    service = StudentService()
    return service.add_student(payload)


@router.patch("/{roll}", response_model=StudentResponse)
def update_student(roll: int, payload: StudentUpdate):
    service = StudentService()
    return service.update_student(roll, payload)


@router.delete("/{roll}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(roll: int):
    service = StudentService()
    service.delete_student(roll)

@router.get("/{roll}", response_model=StudentResponse)
def get_one_student(roll: int):
    service = StudentService()
    return service.get_student(roll)