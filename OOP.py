class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if 1 <= grade <= 10:
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    lecturer.grades[course] = [grade]
            else:
                print('Ошибка: оценка должна быть от 1 до 10')
        else:
            print('Ошибка')

    def average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0

    def __str__(self):
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished = ', '.join(self.finished_courses)
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {self.average_grade()}\n'
                f'Курсы в процессе изучения: {courses_in_progress}\n'
                f'Завершенные курсы: {finished}')

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'
    
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.average_grade()}')

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
            if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                print('Ошибка')

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'

def average_hw_grade(students, course):
    """Средняя оценка за ДЗ по всем студентам в рамках конкретного курса."""
    grades = []
    for student in students:
        if course in student.grades:
            grades += student.grades[course]
    return round(sum(grades) / len(grades), 1) if grades else 0

def average_lecture_grade(lecturers, course):
    """Средняя оценка за лекции всех лекторов в рамках курса."""
    grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            grades += lecturer.grades[course]
    return round(sum(grades) / len(grades), 1) if grades else 0



# lecturer = Lecturer('Иван', 'Иванов')
# reviewer = Reviewer('Пётр', 'Петров')
# student = Student('Алёхина', 'Ольга', 'Ж')

# student.courses_in_progress += ['Python', 'Java']
# lecturer.courses_attached += ['Python', 'C++']
# reviewer.courses_attached += ['Python', 'C++']

# print(student.rate_lecture(lecturer, 'Python', 7))
# print(student.rate_lecture(lecturer, 'Java', 8))
# print(student.rate_lecture(lecturer, 'С++', 8))
# print(student.rate_lecture(reviewer, 'Python', 6))

# print(lecturer.grades)

# some_reviewer = Reviewer('Some', 'Buddy')
# some_lecturer = Lecturer('Some', 'Buddy')
# some_lecturer_2 = Lecturer('Some_2', 'Buddy_2')
# some_student = Student('Ruoy', 'Eman', 'M')

# some_student.courses_in_progress += ['Python', 'Git']
# some_student.finished_courses += ['Введение в программирование']
# some_lecturer.grades = {'Python': [10, 10]}
# some_lecturer_2.grades = {'Python': [10, 10]}
# some_student.grades = {'Python': [10, 9]}

# print(some_reviewer)
# print()
# print(some_lecturer)
# print()
# print(some_student)

# # Сравнение
# lecturer2 = Lecturer('Анна', 'Смирнова')
# print(some_lecturer > lecturer2)   # True (у lecturer2 нет оценок, средняя = 0)
# print(some_lecturer == some_lecturer_2)

# По 2 экземпляра каждого класса
student1 = Student('Ruoy', 'Eman', 'М')
student2 = Student('Алёхина', 'Ольга', 'Ж')

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Some', 'Buddy')

reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Анна', 'Смирнова')

# Настройка курсов
student1.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python', 'Введение в программирование']

lecturer1.courses_attached += ['Python', 'C++']
lecturer2.courses_attached += ['Python', 'Git']

reviewer1.courses_attached += ['Python', 'C++']
reviewer2.courses_attached += ['Python', 'Git']

# rate_hw: рецензенты ставят оценки студентам
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Python', 8)
reviewer2.rate_hw(student1, 'Git', 9)
reviewer2.rate_hw(student2, 'Python', 7)
reviewer2.rate_hw(student2, 'Введение в программирование', 10)
reviewer1.rate_hw(student2, 'C++', 5)   # Ошибка: у student2 нет курса C++

# rate_lecture: студенты ставят оценки лекторам
student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer2, 'Git', 8)
student2.rate_lecture(lecturer1, 'Python', 7)
student2.rate_lecture(lecturer2, 'C++', 6)     # Ошибка: lecturer2 не ведёт C++
student1.rate_lecture(reviewer1, 'Python', 5)  # Ошибка: reviewer не лектор

# add_courses
student1.add_courses('Введение в программирование')

# Вывод информации о всех объектах
print(reviewer1)
print(reviewer2)
print(lecturer1)
print(lecturer2)
print(student1)
print(student2)

# Сравнение
print(student1 > student2)        # True
print(student1 == student2)       # False
print(lecturer1 >= lecturer2)     # True

# Вызов функций
students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print(average_hw_grade(students, 'Python'))      # 8.3
print(average_hw_grade(students, 'Git'))         # 9.0
print(average_lecture_grade(lecturers, 'Python'))  # 8.7
print(average_lecture_grade(lecturers, 'Git'))     # 8.0