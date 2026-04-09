"""
Custom hooks that trigger on database operations
These are pre-save and post-save hooks for logging, validation, etc.
"""

class CustomHooks:
    """Container for all hook functions"""
    
    @staticmethod
    def pre_save_student(data):
        """Hook triggered before saving a student"""
        # Validate that enrollment year is not in the future
        from datetime import datetime
        if data.get('enrollment_year', 0) > datetime.now().year:
            raise ValueError("Год поступления не может быть в будущем")
        
        # Log the operation
        print(f"[HOOK] Pre-save student: {data.get('last_name')} {data.get('first_name')}")
        return data
    
    @staticmethod
    def post_save_student(student):
        """Hook triggered after saving a student"""
        print(f"[HOOK] Post-save student: Student {student.id} was saved/updated")
        # Here you could send email notifications, update caches, etc.
        return True
    
    @staticmethod
    def pre_save_grade(data):
        """Hook triggered before saving a grade"""
        # Validate grade range
        if data.get('grade', 0) < 2 or data.get('grade', 0) > 5:
            raise ValueError("Оценка должна быть от 2 до 5")
        
        print(f"[HOOK] Pre-save grade: {data.get('grade')} for student {data.get('student_id')}")
        return data
    
    @staticmethod
    def post_save_grade(grade):
        """Hook triggered after saving a grade"""
        print(f"[HOOK] Post-save grade: Grade {grade.id} was saved")
        # Calculate average grade for student, update statistics, etc.
        return True
    
    @staticmethod
    def pre_delete_student(student_id):
        """Hook triggered before deleting a student"""
        print(f"[HOOK] Pre-delete student: Student {student_id} is about to be deleted")
        return True
    
    @staticmethod
    def post_delete_student(student_id):
        """Hook triggered after deleting a student"""
        print(f"[HOOK] Post-delete student: Student {student_id} was deleted")
        return True

# Custom exception classes
class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass

class DatabaseOperationError(Exception):
    """Custom exception for database operation errors"""
    pass

class StudentNotFoundError(Exception):
    """Custom exception when student is not found"""
    pass

class CurriculumNotFoundError(Exception):
    """Custom exception when curriculum entry is not found"""
    pass

class GradeNotFoundError(Exception):
    """Custom exception when grade is not found"""
    pass