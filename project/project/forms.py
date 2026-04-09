from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, NumberRange, Optional, ValidationError
from datetime import datetime

class StudentForm(FlaskForm):
    last_name = StringField('Фамилия', validators=[DataRequired(), Length(max=50)])
    first_name = StringField('Имя', validators=[DataRequired(), Length(max=50)])
    patronymic = StringField('Отчество', validators=[Optional(), Length(max=50)])
    enrollment_year = IntegerField('Год поступления', 
                                   validators=[DataRequired(), NumberRange(min=2000, max=datetime.now().year+1)])
    study_form = SelectField('Форма обучения', 
                             choices=[('дневная', 'Дневная'), ('вечерняя', 'Вечерняя'), ('заочная', 'Заочная')],
                             validators=[DataRequired()])
    group_name = StringField('Номер/название группы', validators=[DataRequired(), Length(max=50)])
    submit = SubmitField('Сохранить')

class CurriculumForm(FlaskForm):
    specialty_name = StringField('Название специальности', validators=[DataRequired(), Length(max=100)])
    discipline_name = StringField('Дисциплина', validators=[DataRequired(), Length(max=100)])
    semester = IntegerField('Семестр', validators=[DataRequired(), NumberRange(min=1, max=12)])
    hours = IntegerField('Количество часов', validators=[DataRequired(), NumberRange(min=1, max=1000)])
    assessment_form = SelectField('Форма отчетности', 
                                  choices=[('экзамен', 'Экзамен'), ('зачет', 'Зачет')],
                                  validators=[DataRequired()])
    submit = SubmitField('Сохранить')

class GradeForm(FlaskForm):
    year = IntegerField('Год', validators=[DataRequired(), NumberRange(min=2000, max=datetime.now().year+5)])
    semester = IntegerField('Семестр', validators=[DataRequired(), NumberRange(min=1, max=12)])
    student_id = SelectField('Студент', coerce=int, validators=[DataRequired()])
    discipline_id = SelectField('Дисциплина', coerce=int, validators=[DataRequired()])
    grade = IntegerField('Оценка', validators=[DataRequired(), NumberRange(min=2, max=5)])
    submit = SubmitField('Сохранить')
    
    def __init__(self, *args, **kwargs):
        super(GradeForm, self).__init__(*args, **kwargs)
        from models import StudentModel, CurriculumModel
        self.student_id.choices = [(s.id, s.full_name()) for s in StudentModel.get_all()]
        self.discipline_id.choices = [(c.id, f"{c.discipline_name} (семестр {c.semester})") 
                                      for c in CurriculumModel.get_all()]