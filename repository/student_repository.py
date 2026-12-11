from db import session_local
from model.student import Students


class StudentRepository:
    def __init__(self):
        self.db = session_local()

    def get_all_student(self):
        return self.db.query(Students).all()

    def get_student_by_roll(self, roll: int):
        return self.db.query(Students).filter(Students.roll == roll).first()

    def create_student(self, student: Students):
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    def update_student(self, roll: str, data: dict):
        student = self.db.query(Students).filter(Students.roll == roll).first()
        if student:
            for key, value in data.items():
                setattr(student, key, value)
            self.db.merge(student)
            self.db.commit()
            self.db.refresh(student)
            return student
        return None

    def delete_student(self, roll: int):
        student = self.db.query(Students).filter(Students.roll == roll).first()
        if student:
            self.db.delete(student)
            self.db.commit()
        return None