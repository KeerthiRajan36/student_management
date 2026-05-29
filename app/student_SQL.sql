CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(100)
);

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100),
    department_id INT,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

CREATE TABLE courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(100)
);

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY,
    student_id INT,
    course_id INT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

-- Departments
INSERT INTO departments VALUES
(1, 'Computer Science'),
(2, 'Mechanical'),
(3, 'Electrical');

-- Students
INSERT INTO students VALUES
(101, 'Arun', 1),
(102, 'Priya', 1),
(103, 'Kavin', 2),
(104, 'Sneha', 3),
(105, 'Rahul', 2);

-- Courses
INSERT INTO courses VALUES
(201, 'Java Programming'),
(202, 'Database Management'),
(203, 'Python Programming'),
(204, 'Data Structures');

-- Enrollments
INSERT INTO enrollments VALUES
(1, 101, 201),
(2, 101, 202),
(3, 101, 203),
(4, 102, 201),
(5, 102, 204),
(6, 103, 202),
(7, 104, 201),
(8, 104, 202),
(9, 104, 203);


-- 1. Find Students Enrolled in Multiple Courses
SELECT 
    s.student_id,
    s.student_name,
    COUNT(e.course_id) AS total_courses
FROM students s
JOIN enrollments e 
    ON s.student_id = e.student_id
GROUP BY s.student_id, s.student_name
HAVING COUNT(e.course_id) > 1;


-- 2. Calculate Total Students in Each Course
SELECT 
    c.course_id,
    c.course_name,
    COUNT(e.student_id) AS total_students
FROM courses c
LEFT JOIN enrollments e 
    ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
ORDER BY total_students DESC;


-- 3. Find Top Enrolled Course

SELECT 
    c.course_id,
    c.course_name,
    COUNT(e.student_id) AS total_students
FROM courses c
JOIN enrollments e 
    ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
ORDER BY total_students DESC
LIMIT 1;


-- 4. List Students Not Enrolled in Any Course
SELECT 
    s.student_id,
    s.student_name
FROM students s
LEFT JOIN enrollments e 
    ON s.student_id = e.student_id
WHERE e.student_id IS NULL;



-- 5. Generate Department-wise Student Count
SELECT 
    d.department_id,
    d.department_name,
    COUNT(s.student_id) AS total_students
FROM departments d
LEFT JOIN students s 
    ON d.department_id = s.department_id
GROUP BY d.department_id, d.department_name
ORDER BY total_students DESC;