# School Management System

A Python-based school management system developed to practise
object-oriented programming (OOP), data structures and algorithmic
efficiency.

## Overview

The system consists of two interacting classes:

- **School** – Manages student registration, removal, school capacity
  and student records.
- **Student** – Stores individual student information, including
  names, year groups, classes and enrolled subjects.

The project demonstrates object composition by storing instances
of the Student class within the School class.

## Features

- Student registration and removal
- Automatic allocation and recycling of unique student IDs
- School capacity management
- Student lookup by ID
- Filtering students by subject and year group
- Subject enrolment and withdrawal
- Automatic promotion of all students to the next academic year
- Counting students enrolled in a particular subject

## Data Structures and Design Decisions

### Dictionaries

Student records are stored in a dictionary, with unique student
IDs as keys and Student objects as values, enabling O(1) average
time complexity for student lookups and removal.

### Sets

Sets are used to store enrolled subjects, preventing duplicate
entries and enabling O(1) average membership checks.

Available student IDs are stored in a set containing integers
from 1 to the school's maximum capacity. During registration,
an arbitrary available ID is allocated using the pop() method.
When a student is removed, their ID is returned to the available
ID pool for future reuse.

Search results are also returned as sets, allowing efficient
filtering through set operations such as intersection, union
and difference.

## Example Usage

```python
school = School('Durham', 100)

school.register('John', 'Smith', 12, 'A', ['Maths', 'Physics'])
school.register('Jane', 'Doe', 12, 'B', ['Maths', 'Chemistry'])

print(school.subject_count('Maths'))

# Find students studying both Maths and Physics
print(school.subject_search('Maths') & school.subject_search('Physics'))

# Promote all students
school.promote_all()
