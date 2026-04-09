from database import db, Student, Specialty, Curriculum, Grade
from sqlalchemy import func

class StudentModel:
    @staticmethod
    def count_by_study_form(study_form):
        """Count students by study form"""
        return Student.query.filter_by(study_form=study_form).count()
    
    @staticmethod
    def get_all():
        return Student.query.all()
    
    @staticmethod
    def get_by_id(student_id):
        return Student.query.get(student_id)
    
    @staticmethod
    def create(data):
        student = Student(**data)
        db.session.add(student)
        db.session.commit()
        return student
    
    @staticmethod
    def update(student_id, data):
        student = Student.query.get(student_id)
        if student:
            for key, value in data.items():
                setattr(student, key, value)
            db.session.commit()
        return student
    
    @staticmethod
    def delete(student_id):
        student = Student.query.get(student_id)
        if student:
            db.session.delete(student)
            db.session.commit()
            return True
        return False

class CurriculumModel:
    @staticmethod
    def get_discipline_info(discipline_name):
        """Get hours and assessment form for a discipline"""
        discipline = Curriculum.query.filter_by(discipline_name=discipline_name).first()
        if discipline:
            return {
                'hours': discipline.hours,
                'assessment_form': discipline.assessment_form,
                'semester': discipline.semester,
                'specialty': discipline.specialty.name
            }
        return None
    
    @staticmethod
    def get_all():
        return Curriculum.query.all()
    
    @staticmethod
    def get_by_id(curriculum_id):
        return Curriculum.query.get(curriculum_id)
    
    @staticmethod
    def create(data):
        curriculum = Curriculum(**data)
        db.session.add(curriculum)
        db.session.commit()
        return curriculum
    
    @staticmethod
    def update(curriculum_id, data):
        curriculum = Curriculum.query.get(curriculum_id)
        if curriculum:
            for key, value in data.items():
                setattr(curriculum, key, value)
            db.session.commit()
        return curriculum
    
    @staticmethod
    def delete(curriculum_id):
        curriculum = Curriculum.query.get(curriculum_id)
        if curriculum:
            db.session.delete(curriculum)
            db.session.commit()
            return True
        return False

class GradeModel:
    @staticmethod
    def get_all():
        return Grade.query.all()
    
    @staticmethod
    def get_by_id(grade_id):
        return Grade.query.get(grade_id)
    
    @staticmethod
    def create(data):
        grade = Grade(**data)
        db.session.add(grade)
        db.session.commit()
        return grade
    
    @staticmethod
    def update(grade_id, data):
        grade = Grade.query.get(grade_id)
        if grade:
            for key, value in data.items():
                setattr(grade, key, value)
            db.session.commit()
        return grade
    
    @staticmethod
    def delete(grade_id):
        grade = Grade.query.get(grade_id)
        if grade:
            db.session.delete(grade)
            db.session.commit()
            return True
        return False