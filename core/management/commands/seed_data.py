from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Course, Module, Project, StudentProfile, Review


class Command(BaseCommand):
    help = 'Seed the database with sample courses, modules and data'

    def handle(self, *args, **options):
        self.stdout.write('🌱 Seeding RamSirDeviX database...')

        # Create superuser
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'ramsirdevix@gmail.com', 'admin123')
            self.stdout.write('✅ Admin user created: admin / admin123')

        # Create sample student
        if not User.objects.filter(username='student1').exists():
            student = User.objects.create_user('student1', 'student1@example.com', 'student123',
                                                first_name='Rahul', last_name='Sharma')
            StudentProfile.objects.get_or_create(user=student, defaults={'phone': '9876543210', 'city': 'Indore'})
            self.stdout.write('✅ Sample student created: student1 / student123')

        # Courses data
        courses_data = [
            {
                'title': 'Frontend Full Course',
                'slug': 'frontend-full-course',
                'description': 'Complete frontend development from scratch. Master HTML5, CSS3, JavaScript, Bootstrap and React.js with real-world projects.',
                'overview': 'This comprehensive frontend course takes you from absolute beginner to job-ready developer. You will learn modern HTML5 semantics, CSS3 animations, responsive design, JavaScript ES6+, and React.js framework.',
                'introduction': 'Web development is the backbone of the internet. In this course, we start from the very basics of HTML structure and progressively advance to building dynamic, interactive web applications using React.js.',
                'duration': '3 Months',
                'level': 'beginner',
                'course_type': 'paid',
                'price': 2999,
                'tech_stack': 'HTML CSS JavaScript Bootstrap React.js Git',
                'order': 1,
                'modules': [
                    {'title': 'Introduction to HTML5', 'content': 'HTML (HyperText Markup Language) is the standard markup language for creating web pages.\n\nIn this module you will learn:\n- What is HTML and how browsers render it\n- HTML document structure (DOCTYPE, html, head, body)\n- Semantic HTML5 elements (header, nav, main, footer, article, section)\n- Forms and input types\n- Tables and lists\n- HTML attributes and global attributes\n\nHTML5 introduced many powerful semantic elements that help both developers and search engines understand page structure better.\n\nPractice Exercise: Build a personal profile page using semantic HTML5 elements.', 'duration': '1 Week', 'order': 1, 'youtube_url': ''},
                    {'title': 'CSS3 & Responsive Design', 'content': 'CSS (Cascading Style Sheets) controls the visual presentation of HTML elements.\n\nTopics covered:\n- CSS selectors, specificity and cascade\n- Box model (margin, padding, border, content)\n- Flexbox layout system\n- CSS Grid layout\n- Media queries for responsive design\n- CSS variables (custom properties)\n- CSS animations and transitions\n- CSS pseudo-classes and pseudo-elements\n\nResponsive design ensures your website looks great on all screen sizes — desktop, tablet, and mobile.\n\nProject: Build a fully responsive portfolio page.', 'duration': '2 Weeks', 'order': 2},
                    {'title': 'JavaScript ES6+ Fundamentals', 'content': 'JavaScript makes web pages interactive and dynamic.\n\nWhat you will learn:\n- Variables: var, let, const\n- Data types and type coercion\n- Functions: regular, arrow functions\n- Arrays and array methods (map, filter, reduce)\n- Objects and destructuring\n- ES6+ features: template literals, spread operator, rest parameters\n- DOM manipulation\n- Events and event listeners\n- Fetch API and Promises\n- async/await\n- Local Storage\n\nProject: Build an interactive To-Do app with local storage.', 'duration': '3 Weeks', 'order': 3},
                    {'title': 'Bootstrap 5 Framework', 'content': 'Bootstrap is the worlds most popular CSS framework for responsive, mobile-first websites.\n\nCoverage:\n- Bootstrap grid system (12-column)\n- Utility classes\n- Components: Navbar, Cards, Modal, Carousel\n- Forms and validation\n- Buttons and badges\n- Icons with Bootstrap Icons\n- Customizing Bootstrap with SASS\n\nProject: Build a multi-page website using Bootstrap 5.', 'duration': '1 Week', 'order': 4},
                    {'title': 'React.js Basics to Intermediate', 'content': 'React.js is a JavaScript library for building user interfaces.\n\nTopics:\n- What is React and why use it\n- JSX syntax\n- Components: functional and class-based\n- Props and State\n- useState and useEffect hooks\n- Event handling in React\n- Lists and keys\n- Conditional rendering\n- React Router for navigation\n- Fetching data with Axios\n- Basic state management with Context API\n\nFinal Project: Build a weather app using React and a public API.', 'duration': '4 Weeks', 'order': 5},
                ]
            },
            {
                'title': 'Python Programming (Basic to Advanced)',
                'slug': 'python-programming',
                'description': 'Master Python from basics to advanced topics including OOP, file handling, web scraping, and Django web framework.',
                'overview': 'Python is the most popular programming language used in Data Science, AI/ML, Web Development, and Automation. This course covers everything from Python basics to advanced topics with hands-on projects.',
                'introduction': 'Python is known for its clean syntax and readability. Whether you want to build web apps, analyze data, or automate tasks — Python is the right choice. We start from installation and basic syntax all the way to building Django web applications.',
                'duration': '2.5 Months',
                'level': 'beginner',
                'course_type': 'free',
                'price': 0,
                'tech_stack': 'Python Django Flask OOP NumPy Pandas',
                'order': 2,
                'modules': [
                    {'title': 'Python Basics & Setup', 'content': 'Getting started with Python programming.\n\nIn this module:\n- Installing Python and VS Code / PyCharm\n- Python syntax and indentation\n- Variables and data types (int, float, str, bool, list, tuple, dict, set)\n- Input/output operations\n- String formatting (f-strings)\n- Type conversion\n- Comments and docstrings\n\nHello World program and your first Python script!\n\nExercise: Write programs for basic arithmetic, string manipulation, and user input.', 'duration': '1 Week', 'order': 1},
                    {'title': 'Control Flow & Functions', 'content': 'Control the flow of your Python programs.\n\nTopics:\n- if/elif/else conditions\n- for loops and while loops\n- break, continue, pass\n- Nested loops\n- Functions: defining and calling\n- Function arguments (positional, keyword, default, *args, **kwargs)\n- Return values\n- Lambda functions\n- Scope (local, global, nonlocal)\n- Recursion basics\n\nProject: Number guessing game using functions and loops.', 'duration': '1 Week', 'order': 2},
                    {'title': 'Object Oriented Programming (OOP)', 'content': 'OOP is a programming paradigm that organizes code into objects.\n\nKey concepts:\n- Classes and Objects\n- __init__ constructor method\n- Instance attributes and class attributes\n- Methods: instance, class, and static methods\n- Inheritance (single, multiple)\n- Method overriding\n- Encapsulation (private/protected attributes)\n- Polymorphism\n- Abstract classes\n- Magic/dunder methods (__str__, __repr__, __len__)\n\nProject: Build a Bank Account Management System using OOP.', 'duration': '2 Weeks', 'order': 3},
                    {'title': 'File Handling & Modules', 'content': 'Working with files and organizing code into modules.\n\nCoverage:\n- Reading and writing text files\n- File modes (r, w, a, rb, wb)\n- Working with CSV files using csv module\n- JSON data handling\n- Exception handling (try/except/finally/raise)\n- Custom exceptions\n- Python standard library modules: os, sys, datetime, math, random\n- Creating and importing your own modules\n- Python packages and __init__.py\n- pip package manager\n\nProject: Student Grade Management System with file storage.', 'duration': '1 Week', 'order': 4},
                ]
            },
            {
                'title': 'C / C++ Programming',
                'slug': 'c-cpp-programming',
                'description': 'Learn C and C++ programming from scratch. Master fundamentals, pointers, data structures, and object-oriented programming with C++.',
                'overview': 'C and C++ are foundational programming languages used in system programming, game development, embedded systems, and competitive programming. This course builds a strong programming foundation.',
                'introduction': 'Understanding C and C++ gives you a deep understanding of how computers work. These languages are still widely used in industries like gaming (Unreal Engine), operating systems (Linux kernel), and embedded systems.',
                'duration': '2 Months',
                'level': 'beginner',
                'course_type': 'free',
                'price': 0,
                'tech_stack': 'C C++ OOP Data-Structures Algorithms',
                'order': 3,
                'modules': [
                    {'title': 'C Language Fundamentals', 'content': 'Introduction to C programming — the mother of all languages.\n\nTopics:\n- History and importance of C\n- Setting up GCC / Dev-C++ / Code::Blocks\n- Basic C program structure\n- Data types: int, float, double, char\n- Variables and constants\n- Operators: arithmetic, relational, logical, bitwise\n- printf() and scanf() for I/O\n- Type casting\n\nFirst program: Hello World in C\nExercise: Write programs for area calculation, temperature conversion, and simple calculator.', 'duration': '1 Week', 'order': 1},
                    {'title': 'Pointers & Memory Management', 'content': 'Pointers are one of the most powerful features of C.\n\nWhat you will learn:\n- What is a pointer?\n- Pointer declaration and initialization\n- Dereferencing pointers (*ptr)\n- Pointer arithmetic\n- Pointers and arrays\n- Pointers to functions\n- Double pointers (**ptr)\n- Dynamic memory allocation: malloc(), calloc(), realloc(), free()\n- Memory leaks and how to avoid them\n- NULL pointer and void pointer\n\nThis module is crucial — understanding pointers will make you a stronger programmer in any language.', 'duration': '2 Weeks', 'order': 2},
                    {'title': 'C++ OOP Concepts', 'content': 'C++ extends C with object-oriented programming capabilities.\n\nC++ OOP topics:\n- From C to C++: new features\n- Classes and Objects in C++\n- Constructors and Destructors\n- this pointer\n- Inheritance: single, multiple, multilevel, hierarchical\n- Virtual functions and Runtime Polymorphism\n- Abstract classes and Pure virtual functions\n- Operator Overloading\n- Friend functions and classes\n- Templates (function templates, class templates)\n- STL: vector, map, set, queue, stack\n\nProject: Library Management System using C++ OOP.', 'duration': '3 Weeks', 'order': 3},
                ]
            },
            {
                'title': 'SQL & Database Management (Free)',
                'slug': 'sql-database-free',
                'description': 'Complete SQL course from basics to advanced. Learn database design, queries, joins, stored procedures, and database optimization. Completely FREE!',
                'overview': 'SQL (Structured Query Language) is the language used to communicate with databases. Every software application uses a database. This course covers MySQL and SQLite with practical exercises and real database design projects.',
                'introduction': 'Whether you are a developer, data analyst, or business analyst — SQL is an essential skill. We cover everything from creating your first database table to complex multi-table queries and stored procedures.',
                'duration': '6 Weeks',
                'level': 'beginner',
                'course_type': 'free',
                'price': 0,
                'tech_stack': 'SQL MySQL SQLite Database DBMS',
                'order': 4,
                'modules': [
                    {'title': 'Introduction to Databases & SQL', 'content': 'Understanding databases and the SQL language.\n\nTopics:\n- What is a Database?\n- Types of databases: Relational vs Non-relational\n- RDBMS concepts: tables, rows, columns\n- Installing MySQL / using SQLite\n- SQL categories: DDL, DML, DQL, DCL, TCL\n- Your first SQL commands\n- CREATE DATABASE and USE commands\n- Data types in SQL: INT, VARCHAR, TEXT, DATE, DECIMAL, BOOLEAN\n\nPractice: Create your first database and table for a student records system.', 'duration': '1 Week', 'order': 1},
                    {'title': 'DDL & DML Commands', 'content': 'Create, modify, and manipulate database tables and data.\n\nDDL (Data Definition Language):\n- CREATE TABLE with constraints (PRIMARY KEY, NOT NULL, UNIQUE, DEFAULT, CHECK)\n- ALTER TABLE (ADD, MODIFY, DROP columns)\n- DROP TABLE and TRUNCATE\n- CREATE INDEX for performance\n\nDML (Data Manipulation Language):\n- INSERT INTO (single and multiple rows)\n- SELECT with WHERE, ORDER BY, LIMIT, DISTINCT\n- UPDATE with WHERE clause\n- DELETE with WHERE clause\n- Filtering with: AND, OR, NOT, BETWEEN, IN, LIKE, IS NULL\n\nProject: Student Management Database with CRUD operations.', 'duration': '2 Weeks', 'order': 2},
                    {'title': 'JOINs & Advanced Queries', 'content': 'The real power of SQL — combining data from multiple tables.\n\nJOIN types:\n- INNER JOIN: matching records from both tables\n- LEFT JOIN: all records from left + matching from right\n- RIGHT JOIN: all records from right + matching from left\n- FULL OUTER JOIN: all records from both tables\n- SELF JOIN: joining a table with itself\n- CROSS JOIN\n\nAggregate Functions:\n- COUNT(), SUM(), AVG(), MIN(), MAX()\n- GROUP BY clause\n- HAVING clause (filtering grouped results)\n- Subqueries (nested SELECT)\n- UNION and UNION ALL\n- Views (CREATE VIEW)\n\nProject: E-Commerce database with products, orders, customers, and complex reporting queries.', 'duration': '2 Weeks', 'order': 3},
                    {'title': 'Stored Procedures & Database Design', 'content': 'Advanced SQL and database design principles.\n\nStored Procedures & Functions:\n- Creating stored procedures\n- Procedure parameters (IN, OUT, INOUT)\n- Control flow in procedures: IF, CASE, LOOP\n- User-defined functions\n- Triggers: BEFORE and AFTER triggers\n- Transactions: BEGIN, COMMIT, ROLLBACK, SAVEPOINT\n- ACID properties\n\nDatabase Design:\n- Entity-Relationship (ER) Diagrams\n- Normalization: 1NF, 2NF, 3NF, BCNF\n- Database schema design best practices\n- Indexing strategy for performance\n- Foreign keys and referential integrity\n\nFinal Project: Design and implement a complete Hospital Management Database.', 'duration': '1 Week', 'order': 4},
                ]
            }
        ]

        for cd in courses_data:
            modules_data = cd.pop('modules')
            course, created = Course.objects.get_or_create(slug=cd['slug'], defaults=cd)
            if created:
                self.stdout.write(f'✅ Course created: {course.title}')
                for md in modules_data:
                    Module.objects.create(course=course, **md)
                    self.stdout.write(f'   📚 Module: {md["title"]}')
            else:
                self.stdout.write(f'⏭️  Course exists: {course.title}')

        # Sample projects
        projects_data = [
            {'title': 'Personal Portfolio Website', 'description': 'Responsive portfolio built with HTML, CSS and JavaScript with smooth animations.', 'tech_stack': 'HTML CSS JavaScript', 'order': 1},
            {'title': 'Student Grade Management System', 'description': 'Python-based CRUD system for managing student records and grades with file storage.', 'tech_stack': 'Python File-Handling', 'order': 2},
            {'title': 'E-Commerce Database Design', 'description': 'Complete relational database design for an e-commerce platform with complex SQL queries.', 'tech_stack': 'SQL MySQL Database', 'order': 3},
            {'title': 'Weather App with React', 'description': 'React application consuming OpenWeather API with beautiful UI and real-time data.', 'tech_stack': 'React.js API JavaScript', 'order': 4},
        ]
        for pd in projects_data:
            Project.objects.get_or_create(title=pd['title'], defaults=pd)

        self.stdout.write(self.style.SUCCESS('\n🎉 Database seeding complete!'))
        self.stdout.write('📋 Admin login: http://127.0.0.1:8000/admin/ | admin / admin123')
        self.stdout.write('🎓 Student login: student1 / student123')
        self.stdout.write('🌐 Site: http://127.0.0.1:8000/')
