from flask import Flask, render_template, request, redirect, url_for, flash
from database import db, Student, Specialty, Curriculum, Grade
from models import StudentModel, CurriculumModel, GradeModel
from forms import StudentForm, CurriculumForm, GradeForm
from utils.hooks import CustomHooks, ValidationError, DatabaseOperationError
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(__file__)), 'instance', 'students.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()
    # Add some default specialties if none exist
    if Specialty.query.count() == 0:
        default_specialties = ['Прикладная информатика', 'Программная инженерия', 'Бизнес-информатика']
        for spec_name in default_specialties:
            specialty = Specialty(name=spec_name)
            db.session.add(specialty)
        db.session.commit()

# Home route
@app.route('/')
def index():
    return render_template('index.html')

# Student routes
@app.route('/students')
def students():
    students_list = StudentModel.get_all()
    return render_template('students.html', students=students_list)

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    form = StudentForm()
    if form.validate_on_submit():
        try:
            data = {
                'last_name': form.last_name.data,
                'first_name': form.first_name.data,
                'patronymic': form.patronymic.data,
                'enrollment_year': form.enrollment_year.data,
                'study_form': form.study_form.data,
                'group_name': form.group_name.data
            }
            
            # Apply pre-save hook
            data = CustomHooks.pre_save_student(data)
            
            student = StudentModel.create(data)
            
            # Apply post-save hook
            CustomHooks.post_save_student(student)
            
            flash('Студент успешно добавлен!', 'success')
            return redirect(url_for('students'))
        except ValidationError as e:
            flash(str(e), 'danger')
        except Exception as e:
            flash(f'Ошибка при добавлении студента: {str(e)}', 'danger')
    
    return render_template('add_student.html', form=form)

@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    student = StudentModel.get_by_id(student_id)
    if not student:
        flash('Студент не найден', 'danger')
        return redirect(url_for('students'))
    
    form = StudentForm(obj=student)
    if form.validate_on_submit():
        try:
            data = {
                'last_name': form.last_name.data,
                'first_name': form.first_name.data,
                'patronymic': form.patronymic.data,
                'enrollment_year': form.enrollment_year.data,
                'study_form': form.study_form.data,
                'group_name': form.group_name.data
            }
            
            # Apply pre-save hook
            data = CustomHooks.pre_save_student(data)
            
            student = StudentModel.update(student_id, data)
            
            # Apply post-save hook
            CustomHooks.post_save_student(student)
            
            flash('Данные студента успешно обновлены!', 'success')
            return redirect(url_for('students'))
        except ValidationError as e:
            flash(str(e), 'danger')
        except Exception as e:
            flash(f'Ошибка при обновлении: {str(e)}', 'danger')
    
    return render_template('edit_student.html', form=form, student=student)

@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):
    try:
        # Apply pre-delete hook
        CustomHooks.pre_delete_student(student_id)
        
        if StudentModel.delete(student_id):
            # Apply post-delete hook
            CustomHooks.post_delete_student(student_id)
            flash('Студент успешно удален!', 'success')
        else:
            flash('Студент не найден', 'danger')
    except Exception as e:
        flash(f'Ошибка при удалении: {str(e)}', 'danger')
    
    return redirect(url_for('students'))

# Curriculum routes
@app.route('/curriculum')
def curriculum():
    curriculum_list = CurriculumModel.get_all()
    return render_template('curriculum.html', curriculum_list=curriculum_list)

@app.route('/add_curriculum', methods=['GET', 'POST'])
def add_curriculum():
    form = CurriculumForm()
    if form.validate_on_submit():
        try:
            # Check if specialty exists, if not create it
            specialty = Specialty.query.filter_by(name=form.specialty_name.data).first()
            if not specialty:
                specialty = Specialty(name=form.specialty_name.data)
                db.session.add(specialty)
                db.session.commit()
            
            data = {
                'specialty_id': specialty.id,
                'discipline_name': form.discipline_name.data,
                'semester': form.semester.data,
                'hours': form.hours.data,
                'assessment_form': form.assessment_form.data
            }
            
            curriculum = CurriculumModel.create(data)
            flash('Дисциплина успешно добавлена в учебный план!', 'success')
            return redirect(url_for('curriculum'))
        except Exception as e:
            flash(f'Ошибка при добавлении: {str(e)}', 'danger')
    
    return render_template('add_curriculum.html', form=form)

@app.route('/edit_curriculum/<int:curriculum_id>', methods=['GET', 'POST'])
def edit_curriculum(curriculum_id):
    curriculum = CurriculumModel.get_by_id(curriculum_id)
    if not curriculum:
        flash('Дисциплина не найдена', 'danger')
        return redirect(url_for('curriculum'))
    
    # Create form with existing data
    form = CurriculumForm()
    if request.method == 'GET':
        form.specialty_name.data = curriculum.specialty.name
        form.discipline_name.data = curriculum.discipline_name
        form.semester.data = curriculum.semester
        form.hours.data = curriculum.hours
        form.assessment_form.data = curriculum.assessment_form
    
    if form.validate_on_submit():
        try:
            # Check if specialty exists
            specialty = Specialty.query.filter_by(name=form.specialty_name.data).first()
            if not specialty:
                specialty = Specialty(name=form.specialty_name.data)
                db.session.add(specialty)
                db.session.commit()
            
            data = {
                'specialty_id': specialty.id,
                'discipline_name': form.discipline_name.data,
                'semester': form.semester.data,
                'hours': form.hours.data,
                'assessment_form': form.assessment_form.data
            }
            
            CurriculumModel.update(curriculum_id, data)
            flash('Учебный план успешно обновлен!', 'success')
            return redirect(url_for('curriculum'))
        except Exception as e:
            flash(f'Ошибка при обновлении: {str(e)}', 'danger')
    
    return render_template('edit_curriculum.html', form=form, curriculum=curriculum)

@app.route('/delete_curriculum/<int:curriculum_id>')
def delete_curriculum(curriculum_id):
    try:
        if CurriculumModel.delete(curriculum_id):
            flash('Дисциплина успешно удалена из учебного плана!', 'success')
        else:
            flash('Дисциплина не найдена', 'danger')
    except Exception as e:
        flash(f'Ошибка при удалении: {str(e)}', 'danger')
    
    return redirect(url_for('curriculum'))

# Grade routes
@app.route('/grades')
def grades():
    grades_list = Grade.query.all()
    return render_template('grades.html', grades=grades_list)

@app.route('/add_grade', methods=['GET', 'POST'])
def add_grade():
    form = GradeForm()
    
    # Refresh choices for dropdowns
    form.student_id.choices = [(s.id, s.full_name()) for s in StudentModel.get_all()]
    form.discipline_id.choices = [(c.id, f"{c.discipline_name} (семестр {c.semester})") 
                                  for c in CurriculumModel.get_all()]
    
    if form.validate_on_submit():
        try:
            data = {
                'year': form.year.data,
                'semester': form.semester.data,
                'student_id': form.student_id.data,
                'discipline_id': form.discipline_id.data,
                'grade': form.grade.data
            }
            
            # Apply pre-save hook
            data = CustomHooks.pre_save_grade(data)
            
            grade = GradeModel.create(data)
            
            # Apply post-save hook
            CustomHooks.post_save_grade(grade)
            
            flash('Оценка успешно добавлена!', 'success')
            return redirect(url_for('grades'))
        except ValidationError as e:
            flash(str(e), 'danger')
        except Exception as e:
            flash(f'Ошибка при добавлении оценки: {str(e)}', 'danger')
    
    return render_template('add_grade.html', form=form)

@app.route('/edit_grade/<int:grade_id>', methods=['GET', 'POST'])
def edit_grade(grade_id):
    grade = GradeModel.get_by_id(grade_id)
    if not grade:
        flash('Оценка не найдена', 'danger')
        return redirect(url_for('grades'))
    
    form = GradeForm(obj=grade)
    form.student_id.choices = [(s.id, s.full_name()) for s in StudentModel.get_all()]
    form.discipline_id.choices = [(c.id, f"{c.discipline_name} (семестр {c.semester})") 
                                  for c in CurriculumModel.get_all()]
    
    if form.validate_on_submit():
        try:
            data = {
                'year': form.year.data,
                'semester': form.semester.data,
                'student_id': form.student_id.data,
                'discipline_id': form.discipline_id.data,
                'grade': form.grade.data
            }
            
            # Apply pre-save hook
            data = CustomHooks.pre_save_grade(data)
            
            GradeModel.update(grade_id, data)
            flash('Оценка успешно обновлена!', 'success')
            return redirect(url_for('grades'))
        except ValidationError as e:
            flash(str(e), 'danger')
        except Exception as e:
            flash(f'Ошибка при обновлении: {str(e)}', 'danger')
    
    return render_template('edit_grade.html', form=form, grade=grade)

@app.route('/delete_grade/<int:grade_id>')
def delete_grade(grade_id):
    try:
        if GradeModel.delete(grade_id):
            flash('Оценка успешно удалена!', 'success')
        else:
            flash('Оценка не найдена', 'danger')
    except Exception as e:
        flash(f'Ошибка при удалении: {str(e)}', 'danger')
    
    return redirect(url_for('grades'))

# Statistics route
@app.route('/stats')
def stats():
    # Task 1: Count students by study form
    daily_count = StudentModel.count_by_study_form('дневная')
    evening_count = StudentModel.count_by_study_form('вечерняя')
    correspondence_count = StudentModel.count_by_study_form('заочная')
    
    # Task 2: Get discipline info (example - can be expanded with form input)
    discipline_info = None
    discipline_name = request.args.get('discipline_name')
    if discipline_name:
        discipline_info = CurriculumModel.get_discipline_info(discipline_name)
    
    return render_template('stats.html', 
                         daily_count=daily_count,
                         evening_count=evening_count,
                         correspondence_count=correspondence_count,
                         discipline_info=discipline_info)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
