from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# Association tables for many-to-many relationships if needed
# For now, we'll use direct relationships

class Student(db.Model):
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    last_name = db.Column(db.String(50), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    patronymic = db.Column(db.String(50))
    enrollment_year = db.Column(db.Integer, nullable=False)
    study_form = db.Column(db.String(20), nullable=False)  # дневная/вечерняя/заочная
    group_name = db.Column(db.String(50), nullable=False)
    
    # Relationships
    grades = db.relationship('Grade', backref='student', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Student {self.last_name} {self.first_name}>'
    
    def full_name(self):
        return f'{self.last_name} {self.first_name} {self.patronymic}'.strip()

class Specialty(db.Model):
    __tablename__ = 'specialties'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    
    # Relationships
    curricula = db.relationship('Curriculum', backref='specialty', lazy=True)

class Curriculum(db.Model):
    __tablename__ = 'curriculum'
    
    id = db.Column(db.Integer, primary_key=True)
    specialty_id = db.Column(db.Integer, db.ForeignKey('specialties.id'), nullable=False)
    discipline_name = db.Column(db.String(100), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    hours = db.Column(db.Integer, nullable=False)
    assessment_form = db.Column(db.String(20), nullable=False)  # экзамен/зачет
    
    # Relationships
    grades = db.relationship('Grade', backref='curriculum', lazy=True)
    
    def __repr__(self):
        return f'<Curriculum {self.discipline_name} - Semester {self.semester}>'

class Grade(db.Model):
    __tablename__ = 'grades'
    
    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.Integer, nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    discipline_id = db.Column(db.Integer, db.ForeignKey('curriculum.id'), nullable=False)
    grade = db.Column(db.Integer, nullable=False)  # 2-5 or 0-100
    
    # Composite unique constraint to prevent duplicate entries
    __table_args__ = (db.UniqueConstraint('year', 'semester', 'student_id', 'discipline_id', name='unique_grade'),)
    
    def __repr__(self):
        return f'<Grade {self.grade} for Student {self.student_id}>'