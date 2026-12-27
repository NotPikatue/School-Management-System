
class Student:
    def __init__(self,first_name,last_name,year_group,class_,subjects):
        self.first_name = first_name.capitalize()
        self.last_name = last_name.capitalize()
        self.year_group = year_group
        self.class_ = class_.upper()
        self.subjects = set(map(lambda x: x.capitalize(), subjects))

    def display_year(self):
        return self.year_group

    def display_subjects(self):
        return self.subjects

    def add_subject(self,subject):
        if subject.capitalize() not in self.subjects:
            self.subjects.add(subject.capitalize())
        else:
            print(f'{self.first_name} {self.last_name} already does {subject}')

    def withdraw_subject(self, subject):
        if subject.capitalize() not in self.subjects:
            print(f'{self.first_name} {self.last_name} does not do {subject} in the first place')
        else:
            self.subjects.remove(subject.capitalize())

    def change_class(self,new_class):
        self.class_ = new_class

    def new_year(self):
        self.year_group +=1

    def __repr__(self):
        return f'Student(name="{self.first_name} {self.last_name}", year_group="{self.year_group}", class_="{self.class_}", subjects={self.subjects})'

    def __str__(self):
        return f'{self.first_name} {self.last_name} in year {self.year_group} from class {self.class_} does: {', '.join(self.subjects)}'


class School:

    def __init__(self,name, size):
        self.name = name.title()
        self.size = size
        self.students = {}
        self.count = len(self.students)
        self.ids = set(i for i in range(1,self.size+1))



    def register(self,first_name, last_name, year_group, class_, subjects):
        if self.count >= self.size:
            print(f'The school has reached the max capacity of {self.size} so {first_name} {last_name} cannot be registered')
        else:
            self.count+=1
            id = self.ids.pop()
            self.students[id] = Student(first_name=first_name, last_name=last_name, year_group=year_group, class_=class_, subjects=subjects)
    '''
    self.students = {0000: Student('izuku', 'midoria', 1, '1a', ['maths','physics', 'chemistry', 'history']}
    '''
    def remove(self,id):
        if id in self.students:
            self.count -= 1
            del self.students[id]
            self.ids.add(id)
        else:
            print(f'ID number {id} is invalid')

    def id_search(self,id):
        temp_search = self.students.get(id)
        if temp_search is not None:
            print(temp_search)
        else:
            print(f'id number {id} is not registered')

    def subject_search(self,subject):
        ids = set()
        for id in self.students:
            student = self.students[id]
            if subject.capitalize() in student.display_subjects():
                ids.add(id)
        return (ids)


    def year_search(self,year):
        ids = set()
        for id in self.students:
            student = self.students[id]
            if year == student.display_year():
                ids.add(id)
        return (ids)

    def promote_all(self):
        for id in self.students:
            student = self.students[id]
            student.new_year()

    def subject_count(self,subject):
        return (len(self.subject_search(subject=subject)))

    def display_all(self):
        return self.students
    
#test cases

UA = School('UA', 100)
UA.register('izuku', 'midoria', 1, '1a', ['maths','physics', 'chemistry', 'history'])
UA.register('katuski', 'bakugo', 1, '1a', ['maths','physics', 'chemistry', 'history'])
UA.subject_search('Maths')

print(UA.subject_count('maths'))
