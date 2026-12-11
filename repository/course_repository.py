from db import session_local
from model.subjects import Subjects


class CourseRepository:
    def __init__(self):
        self.db = session_local()

    def get_course_by_roll(self, roll: int):
        return self.db.query(Subjects).filter(Subjects.student_roll == roll).first()

    def add_subject_score(self, subject: Subjects):
        self.db.add(subject)
        self.db.commit()

    def delete_subject_score(self, subject: Subjects):
        self.db.delete(subject)
        self.db.commit()

    def update_score(self, subject: Subjects):
        self.db.merge(subject)
        self.db.commit()
        self.db.refresh(subject)
        return subject
