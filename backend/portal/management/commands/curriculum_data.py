"""Authentic Telangana JNTUH R22 & GNITC R22 curriculum data for Colleges, Branches, Semesters, Subjects, and Flagship Question Banks."""

COLLEGES = [
    {
        'code': 'GNITC',
        'name': 'Guru Nanak Institutions Technical Campus',
        'location': 'Ibrahimpatnam, Hyderabad',
        'affiliation': 'JNTUH Affiliated • Autonomous',
        'regulation': 'R22',
        'description': 'Flagship autonomous engineering campus offering JNTUH R22 aligned UG & PG programs.',
        'icon': 'landmark',
        'accent_color': '#B47B2B',
        'order': 1,
    },
    {
        'code': 'GNIT',
        'name': 'Guru Nanak Institute of Technology',
        'location': 'Ibrahimpatnam, Hyderabad',
        'affiliation': 'JNTUH Affiliated • Autonomous',
        'regulation': 'R22',
        'description': 'Premier technical institute focused on outcome-based engineering education under R22.',
        'icon': 'building',
        'accent_color': '#2563EB',
        'order': 2,
    },
    {
        'code': 'GNU',
        'name': 'Guru Nanak University',
        'location': 'Ibrahimpatnam, Hyderabad',
        'affiliation': 'Telangana Private University',
        'regulation': 'R22',
        'description': 'Multidisciplinary university with industry-aligned engineering & AI curricula.',
        'icon': 'graduation',
        'accent_color': '#059669',
        'order': 3,
    },
    {
        'code': 'JNTUH',
        'name': 'JNTUH University College of Engineering',
        'location': 'Kukatpally, Hyderabad',
        'affiliation': 'Constituent University Campus',
        'regulation': 'R22',
        'description': 'Telangana state technological university defining the R22 B.Tech academic framework.',
        'icon': 'university',
        'accent_color': '#7C3AED',
        'order': 4,
    },
    {
        'code': 'CBIT',
        'name': 'Chaitanya Bharathi Institute of Technology',
        'location': 'Gandipet, Hyderabad',
        'affiliation': 'Osmania / Autonomous • R22 Mapped',
        'regulation': 'R22',
        'description': 'Autonomous engineering college in Hyderabad mapped to core R22 quiz practice.',
        'icon': 'school',
        'accent_color': '#DC2626',
        'order': 5,
    },
]

BRANCHES = [
    {
        'code': 'CSE',
        'name': 'Computer Science & Engineering',
        'short_desc': 'Algorithms, Systems, Cloud & Full-Stack',
        'icon': 'laptop',
        'accent_bg': '#EFF6FF',
        'accent_color': '#2563EB',
        'order': 1,
    },
    {
        'code': 'ECE',
        'name': 'Electronics & Communication Engineering',
        'short_desc': 'Signals, VLSI, Embedded & Communications',
        'icon': 'radio',
        'accent_bg': '#ECFDF5',
        'accent_color': '#059669',
        'order': 2,
    },
    {
        'code': 'EEE',
        'name': 'Electrical & Electronics Engineering',
        'short_desc': 'Machines, Power Systems & Control',
        'icon': 'zap',
        'accent_bg': '#FFFBEB',
        'accent_color': '#D97706',
        'order': 3,
    },
    {
        'code': 'IT',
        'name': 'Information Technology',
        'short_desc': 'Networks, Security, Web & Databases',
        'icon': 'globe',
        'accent_bg': '#F0F9FF',
        'accent_color': '#0284C7',
        'order': 4,
    },
    {
        'code': 'CSM',
        'name': 'CSE (AI & Machine Learning)',
        'short_desc': 'Neural Nets, NLP, Deep Learning & AI',
        'icon': 'brain',
        'accent_bg': '#F5F3FF',
        'accent_color': '#7C3AED',
        'order': 5,
    },
    {
        'code': 'CSD',
        'name': 'CSE (Data Science)',
        'short_desc': 'Big Data, Analytics, ML & Visualization',
        'icon': 'bar-chart',
        'accent_bg': '#FFF1F2',
        'accent_color': '#E11D48',
        'order': 6,
    },
    {
        'code': 'ME',
        'name': 'Mechanical Engineering',
        'short_desc': 'Thermodynamics, Design, CAD & Robotics',
        'icon': 'cog',
        'accent_bg': '#F8FAFC',
        'accent_color': '#475569',
        'order': 7,
    },
    {
        'code': 'CE',
        'name': 'Civil Engineering',
        'short_desc': 'Structures, Geotech, Surveying & Water',
        'icon': 'compass',
        'accent_bg': '#FEF3C7',
        'accent_color': '#B45309',
        'order': 8,
    },
]

SEMESTERS = [
    {'number': 1, 'year': 1, 'year_label': '1ST YEAR', 'label': 'Semester 1', 'book_color': 'green'},
    {'number': 2, 'year': 1, 'year_label': '1ST YEAR', 'label': 'Semester 2', 'book_color': 'blue'},
    {'number': 3, 'year': 2, 'year_label': '2ND YEAR', 'label': 'Semester 3', 'book_color': 'orange'},
    {'number': 4, 'year': 2, 'year_label': '2ND YEAR', 'label': 'Semester 4', 'book_color': 'pink'},
    {'number': 5, 'year': 3, 'year_label': '3RD YEAR', 'label': 'Semester 5', 'book_color': 'green'},
    {'number': 6, 'year': 3, 'year_label': '3RD YEAR', 'label': 'Semester 6', 'book_color': 'blue'},
    {'number': 7, 'year': 4, 'year_label': '4TH YEAR', 'label': 'Semester 7', 'book_color': 'orange'},
    {'number': 8, 'year': 4, 'year_label': '4TH YEAR', 'label': 'Semester 8', 'book_color': 'pink'},
]

# Tuple format: (code, jntuh_code, title, category, credits, icon, icon_bg, icon_color)
SUBJECTS_BY_BRANCH_SEM = {
    'CSE': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CH102BS', 'CH102BS', 'Engineering Chemistry', 'Basic Science', 4, 'flask', '#ECFDF5', '#059669'),
            ('CS103ES', 'CS103ES', 'Programming for Problem Solving', 'Engineering Science', 3, 'code', '#EFF6FF', '#2563EB'),
            ('EE104ES', 'EE104ES', 'Basic Electrical Engineering', 'Engineering Science', 2, 'zap', '#FFFBEB', '#D97706'),
            ('ME105ES', 'ME105ES', 'Computer Aided Engineering Graphics', 'Engineering Science', 3, 'layers', '#F8FAFC', '#475569'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'Ordinary Differential Equations & Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('PH202BS', 'PH202BS', 'Applied Physics', 'Basic Science', 4, 'atom', '#F0F9FF', '#0284C7'),
            ('EN204HS', 'EN204HS', 'English for Skill Enhancement', 'Humanities', 2, 'book', '#FFF1F2', '#E11D48'),
            ('EC205ES', 'EC205ES', 'Electronic Devices and Circuits', 'Engineering Science', 2, 'cpu', '#ECFDF5', '#059669'),
            ('CS206ES', 'CS206ES', 'Python Programming', 'Engineering Science', 2, 'terminal', '#FFFBEB', '#D97706'),
        ],
        3: [
            ('CS301PC', 'CS301PC', 'Digital Electronics', 'Core', 3, 'cpu', '#EEF2FF', '#4F46E5'),
            ('CS302PC', 'CS302PC', 'Data Structures', 'Core', 3, 'git-branch', '#EFF6FF', '#2563EB'),
            ('CS303PC', 'CS303PC', 'Computer Oriented Statistical Methods', 'Core', 4, 'bar-chart', '#ECFDF5', '#059669'),
            ('CS304PC', 'CS304PC', 'Computer Organization & Architecture', 'Core', 3, 'server', '#F5F3FF', '#7C3AED'),
            ('CS305PC', 'CS305PC', 'Object Oriented Programming through Java', 'Core', 3, 'code', '#FFFBEB', '#D97706'),
        ],
        4: [
            ('CS401PC', 'CS401PC', 'Discrete Mathematics', 'Core', 3, 'sigma', '#EEF2FF', '#4F46E5'),
            ('SM402MS', 'SM402MS', 'Business Economics & Financial Analysis', 'Humanities', 3, 'trending', '#ECFDF5', '#059669'),
            ('CS403PC', 'CS403PC', 'Operating Systems (R22 IV Sem)', 'Core', 3, 'settings', '#F5F3FF', '#7C3AED'),
            ('CS404PC', 'CS404PC', 'Database Management Systems (R22 IV Sem)', 'Core', 3, 'database', '#EFF6FF', '#2563EB'),
            ('CS405PC', 'CS405PC', 'Software Engineering', 'Core', 3, 'shield', '#FFF1F2', '#E11D48'),
        ],
        # Exact 6 subjects shown in Screenshot 3 (GNITC Sem 5 with JNTUH R22 mapping!)
        5: [
            ('22PC0CS14', 'CS502PC', 'Computer Networks', 'Core', 3, 'globe', '#E0F2FE', '#0284C7'),
            ('22PC0CS13', 'CS501PC', 'Design & Analysis of Algorithms', 'Core', 4, 'repeat', '#DBEAFE', '#2563EB'),
            ('22PE0CS03', 'CS512PE', 'Data Analytics', 'Elective', 3, 'bar-chart', '#ECFDF5', '#059669'),
            ('22PC0CS15', 'CS503PC', 'DevOps', 'Core', 3, 'infinity', '#EFF6FF', '#1D4ED8'),
            ('22PC0CS17', 'CS404PC', 'DBMS', 'Core', 3, 'database', '#EDE9FE', '#6D28D9'),
            ('22PC0CS16', 'CS403PC', 'Operating Systems', 'Core', 3, 'settings', '#F3E8FF', '#7E22CE'),
        ],
        6: [
            ('CS601PC', 'CS601PC', 'Machine Learning', 'Core', 3, 'brain', '#F5F3FF', '#7C3AED'),
            ('CS602PC', 'CS602PC', 'Formal Languages & Automata Theory', 'Core', 3, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CS603PC', 'CS603PC', 'Artificial Intelligence', 'Core', 3, 'sparkles', '#FFFBEB', '#D97706'),
            ('CS611PE', 'CS611PE', 'Software Testing Methodologies', 'Elective', 3, 'shield', '#ECFDF5', '#059669'),
            ('OE601CS', 'OE601CS', 'Cloud Computing (Open Elective I)', 'Elective', 3, 'cloud', '#E0F2FE', '#0284C7'),
        ],
        7: [
            ('CS701PC', 'CS701PC', 'Cryptography and Network Security', 'Core', 3, 'lock', '#FFF1F2', '#E11D48'),
            ('CS702PC', 'CS702PC', 'Compiler Design', 'Core', 3, 'terminal', '#EFF6FF', '#2563EB'),
            ('CS711PE', 'CS711PE', 'Graph Theory', 'Elective', 3, 'git-branch', '#ECFDF5', '#059669'),
            ('CS721PE', 'CS721PE', 'Distributed Systems', 'Elective', 3, 'server', '#F5F3FF', '#7C3AED'),
            ('CS705PC', 'CS705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#FFFBEB', '#D97706'),
        ],
        8: [
            ('SM801MS', 'SM801MS', 'Organizational Behavior', 'Humanities', 3, 'users', '#FFFBEB', '#D97706'),
            ('CS811PE', 'CS811PE', 'Natural Language Processing', 'Elective', 3, 'message', '#F5F3FF', '#7C3AED'),
            ('OE801CS', 'OE801CS', 'Internet of Things (Open Elective III)', 'Elective', 3, 'radio', '#ECFDF5', '#059669'),
            ('CS802PC', 'CS802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#EFF6FF', '#2563EB'),
        ],
    },
    'ECE': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('PH102BS', 'PH102BS', 'Applied Physics', 'Basic Science', 4, 'atom', '#F0F9FF', '#0284C7'),
            ('CS103ES', 'CS103ES', 'C Programming for Engineers', 'Engineering Science', 3, 'code', '#EFF6FF', '#2563EB'),
            ('EC104ES', 'EC104ES', 'Elements of ECE', 'Engineering Science', 1, 'radio', '#ECFDF5', '#059669'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'Ordinary Differential Equations & Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CH202BS', 'CH202BS', 'Engineering Chemistry', 'Basic Science', 4, 'flask', '#ECFDF5', '#059669'),
            ('EE203ES', 'EE203ES', 'Basic Electrical Engineering', 'Engineering Science', 2, 'zap', '#FFFBEB', '#D97706'),
            ('EC204ES', 'EC204ES', 'Electronic Devices and Circuits', 'Core', 3, 'cpu', '#F5F3FF', '#7C3AED'),
        ],
        3: [
            ('EC301PC', 'EC301PC', 'Analog and Digital Electronics', 'Core', 3, 'cpu', '#ECFDF5', '#059669'),
            ('EC302PC', 'EC302PC', 'Network Analysis and Synthesis', 'Core', 3, 'zap', '#FFFBEB', '#D97706'),
            ('EC303PC', 'EC303PC', 'Signals and Systems', 'Core', 4, 'activity', '#EFF6FF', '#2563EB'),
            ('EC304PC', 'EC304PC', 'Probability Theory & Stochastic Processes', 'Core', 3, 'bar-chart', '#F5F3FF', '#7C3AED'),
        ],
        4: [
            ('EC401PC', 'EC401PC', 'Numerical Methods & Complex Variables', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('EC402PC', 'EC402PC', 'Electromagnetic Fields & Transmission Lines', 'Core', 3, 'radio', '#E0F2FE', '#0284C7'),
            ('EC403PC', 'EC403PC', 'Analog and Digital Communications', 'Core', 3, 'globe', '#ECFDF5', '#059669'),
            ('EC404PC', 'EC404PC', 'Linear and Digital IC Applications', 'Core', 3, 'cpu', '#FFF1F2', '#E11D48'),
            ('EC405PC', 'EC405PC', 'Electronic Circuit Analysis', 'Core', 3, 'activity', '#FFFBEB', '#D97706'),
        ],
        5: [
            ('EC501PC', 'EC501PC', 'Microprocessors & Microcontrollers', 'Core', 3, 'cpu', '#EEF2FF', '#4F46E5'),
            ('EC502PC', 'EC502PC', 'Control Systems', 'Core', 3, 'sliders', '#ECFDF5', '#059669'),
            ('EC503PC', 'EC503PC', 'Digital Signal Processing', 'Core', 4, 'activity', '#EFF6FF', '#2563EB'),
            ('EC504PC', 'EC504PC', 'Computer Organization & Operating Systems', 'Core', 3, 'server', '#F5F3FF', '#7C3AED'),
            ('EC511PE', 'EC511PE', 'Data Communications & Computer Networks', 'Elective', 3, 'globe', '#E0F2FE', '#0284C7'),
        ],
        6: [
            ('EC601PC', 'EC601PC', 'Antennas and Propagation', 'Core', 3, 'radio', '#ECFDF5', '#059669'),
            ('EC602PC', 'EC602PC', 'VLSI Design', 'Core', 3, 'cpu', '#F5F3FF', '#7C3AED'),
            ('EC603PC', 'EC603PC', 'CMOS Analog IC Design', 'Core', 3, 'layers', '#FFFBEB', '#D97706'),
            ('EC611PE', 'EC611PE', 'Embedded System Design', 'Elective', 3, 'terminal', '#EFF6FF', '#2563EB'),
        ],
        7: [
            ('EC701PC', 'EC701PC', 'Microwave and Optical Communications', 'Core', 3, 'radio', '#E0F2FE', '#0284C7'),
            ('EC711PE', 'EC711PE', 'Radar Systems', 'Elective', 3, 'compass', '#FFF1F2', '#E11D48'),
            ('EC721PE', 'EC721PE', 'Cellular & Mobile Communications', 'Elective', 3, 'globe', '#ECFDF5', '#059669'),
            ('EC705PC', 'EC705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#FFFBEB', '#D97706'),
        ],
        8: [
            ('SM801MS', 'SM801MS', 'Management Science', 'Humanities', 3, 'users', '#FFFBEB', '#D97706'),
            ('EC811PE', 'EC811PE', 'Satellite Communications', 'Elective', 3, 'globe', '#EFF6FF', '#2563EB'),
            ('EC802PC', 'EC802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#ECFDF5', '#059669'),
        ],
    },
    'EEE': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CH102BS', 'CH102BS', 'Engineering Chemistry', 'Basic Science', 4, 'flask', '#ECFDF5', '#059669'),
            ('CS103ES', 'CS103ES', 'C Programming and Data Structures', 'Engineering Science', 3, 'code', '#EFF6FF', '#2563EB'),
            ('EE104ES', 'EE104ES', 'Electrical Circuit Analysis - I', 'Core', 3, 'zap', '#FFFBEB', '#D97706'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'Ordinary Differential Equations & Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('PH202BS', 'PH202BS', 'Applied Physics', 'Basic Science', 4, 'atom', '#F0F9FF', '#0284C7'),
            ('EE204ES', 'EE204ES', 'Electrical Circuit Analysis - II', 'Core', 3, 'zap', '#FFFBEB', '#D97706'),
            ('CS206ES', 'CS206ES', 'Applied Python Programming', 'Engineering Science', 2, 'terminal', '#ECFDF5', '#059669'),
        ],
        3: [
            ('EE301PC', 'EE301PC', 'Numerical Methods & Complex Variables', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('EE302PC', 'EE302PC', 'Electrical Machines - I', 'Core', 3, 'cog', '#FFFBEB', '#D97706'),
            ('EE303PC', 'EE303PC', 'Power Systems - I', 'Core', 3, 'zap', '#EFF6FF', '#2563EB'),
            ('EE304PC', 'EE304PC', 'Analog Electronic Circuits', 'Core', 3, 'cpu', '#ECFDF5', '#059669'),
        ],
        4: [
            ('EE401PC', 'EE401PC', 'Electrical Machines - II', 'Core', 3, 'cog', '#FFFBEB', '#D97706'),
            ('EE402PC', 'EE402PC', 'Control Systems', 'Core', 4, 'sliders', '#F5F3FF', '#7C3AED'),
            ('EE403PC', 'EE403PC', 'Measurements and Instrumentation', 'Core', 3, 'activity', '#ECFDF5', '#059669'),
            ('EE404PC', 'EE404PC', 'Digital Electronics', 'Core', 3, 'cpu', '#EFF6FF', '#2563EB'),
        ],
        5: [
            ('EE501PC', 'EE501PC', 'Power Electronics', 'Core', 4, 'zap', '#FFFBEB', '#D97706'),
            ('EE502PC', 'EE502PC', 'Power Systems - II', 'Core', 3, 'activity', '#EFF6FF', '#2563EB'),
            ('EE503PC', 'EE503PC', 'Microprocessors & Microcontrollers', 'Core', 3, 'cpu', '#F5F3FF', '#7C3AED'),
            ('EE511PE', 'EE511PE', 'Renewable Energy Systems', 'Elective', 3, 'sparkles', '#ECFDF5', '#059669'),
        ],
        6: [
            ('EE601PC', 'EE601PC', 'Power System Protection', 'Core', 3, 'shield', '#FFF1F2', '#E11D48'),
            ('EE602PC', 'EE602PC', 'Power System Operation & Control', 'Core', 3, 'sliders', '#EFF6FF', '#2563EB'),
            ('EE603PC', 'EE603PC', 'Digital Signal Processing', 'Core', 3, 'activity', '#F5F3FF', '#7C3AED'),
        ],
        7: [
            ('EE701PC', 'EE701PC', 'Utilization of Electrical Energy', 'Core', 3, 'zap', '#FFFBEB', '#D97706'),
            ('EE711PE', 'EE711PE', 'Electric and Hybrid Vehicles', 'Elective', 3, 'cog', '#ECFDF5', '#059669'),
            ('EE705PC', 'EE705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#EFF6FF', '#2563EB'),
        ],
        8: [
            ('SM801MS', 'SM801MS', 'Fundamentals of Management', 'Humanities', 3, 'users', '#FFFBEB', '#D97706'),
            ('EE811PE', 'EE811PE', 'Smart Grid Technologies', 'Elective', 3, 'globe', '#ECFDF5', '#059669'),
            ('EE802PC', 'EE802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#EFF6FF', '#2563EB'),
        ],
    },
    'IT': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CH102BS', 'CH102BS', 'Engineering Chemistry', 'Basic Science', 4, 'flask', '#ECFDF5', '#059669'),
            ('CS103ES', 'CS103ES', 'Programming for Problem Solving', 'Engineering Science', 3, 'code', '#EFF6FF', '#2563EB'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'Ordinary Differential Equations & Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('PH202BS', 'PH202BS', 'Applied Physics', 'Basic Science', 4, 'atom', '#F0F9FF', '#0284C7'),
            ('CS206ES', 'CS206ES', 'Python Programming', 'Engineering Science', 2, 'terminal', '#FFFBEB', '#D97706'),
        ],
        3: [
            ('IT301PC', 'IT301PC', 'Digital Electronics', 'Core', 3, 'cpu', '#EEF2FF', '#4F46E5'),
            ('IT302PC', 'IT302PC', 'Data Structures', 'Core', 3, 'git-branch', '#EFF6FF', '#2563EB'),
            ('IT303PC', 'IT303PC', 'Computer Organization & Microprocessors', 'Core', 3, 'server', '#F5F3FF', '#7C3AED'),
            ('IT304PC', 'IT304PC', 'Object Oriented Programming through Java', 'Core', 3, 'code', '#FFFBEB', '#D97706'),
        ],
        4: [
            ('IT401PC', 'IT401PC', 'Discrete Mathematics', 'Core', 3, 'sigma', '#EEF2FF', '#4F46E5'),
            ('IT402PC', 'IT402PC', 'Operating Systems', 'Core', 3, 'settings', '#F5F3FF', '#7C3AED'),
            ('IT403PC', 'IT403PC', 'Database Management Systems', 'Core', 3, 'database', '#EFF6FF', '#2563EB'),
            ('IT404PC', 'IT404PC', 'Software Engineering', 'Core', 3, 'shield', '#FFF1F2', '#E11D48'),
        ],
        5: [
            ('IT501PC', 'IT501PC', 'Automata Theory and Compiler Design', 'Core', 3, 'terminal', '#EEF2FF', '#4F46E5'),
            ('IT502PC', 'IT502PC', 'Algorithm Design and Analysis', 'Core', 4, 'repeat', '#DBEAFE', '#2563EB'),
            ('IT503PC', 'IT503PC', 'Embedded Systems & IoT', 'Core', 3, 'radio', '#ECFDF5', '#059669'),
            ('IT504PC', 'IT504PC', 'Computer Networks', 'Core', 3, 'globe', '#E0F2FE', '#0284C7'),
        ],
        6: [
            ('IT601PC', 'IT601PC', 'Machine Learning', 'Core', 3, 'brain', '#F5F3FF', '#7C3AED'),
            ('IT602PC', 'IT602PC', 'Full Stack Development', 'Core', 3, 'code', '#EFF6FF', '#2563EB'),
            ('IT603PC', 'IT603PC', 'Cloud Computing', 'Core', 3, 'cloud', '#E0F2FE', '#0284C7'),
        ],
        7: [
            ('IT701PC', 'IT701PC', 'Information Security', 'Core', 3, 'lock', '#FFF1F2', '#E11D48'),
            ('IT711PE', 'IT711PE', 'Big Data Analytics', 'Elective', 3, 'bar-chart', '#ECFDF5', '#059669'),
            ('IT705PC', 'IT705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#FFFBEB', '#D97706'),
        ],
        8: [
            ('SM801MS', 'SM801MS', 'Organizational Behavior', 'Humanities', 3, 'users', '#FFFBEB', '#D97706'),
            ('IT802PC', 'IT802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#EFF6FF', '#2563EB'),
        ],
    },
    'CSM': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('PH102BS', 'PH102BS', 'Applied Physics', 'Basic Science', 4, 'atom', '#F0F9FF', '#0284C7'),
            ('CS103ES', 'CS103ES', 'Programming for Problem Solving', 'Engineering Science', 3, 'code', '#EFF6FF', '#2563EB'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'Ordinary Differential Equations & Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CH202BS', 'CH202BS', 'Engineering Chemistry', 'Basic Science', 4, 'flask', '#ECFDF5', '#059669'),
            ('CS206ES', 'CS206ES', 'Python Programming', 'Engineering Science', 2, 'terminal', '#FFFBEB', '#D97706'),
        ],
        3: [
            ('CM301PC', 'CM301PC', 'Mathematical & Statistical Foundations', 'Core', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CM302PC', 'CM302PC', 'Data Structures', 'Core', 3, 'git-branch', '#EFF6FF', '#2563EB'),
            ('CM303PC', 'CM303PC', 'Computer Organization & Architecture', 'Core', 3, 'server', '#F5F3FF', '#7C3AED'),
        ],
        4: [
            ('CM401PC', 'CM401PC', 'Discrete Mathematics', 'Core', 3, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CM402PC', 'CM402PC', 'Operating Systems', 'Core', 3, 'settings', '#F5F3FF', '#7C3AED'),
            ('CM403PC', 'CM403PC', 'Database Management Systems', 'Core', 3, 'database', '#EFF6FF', '#2563EB'),
            ('CM404PC', 'CM404PC', 'Software Engineering', 'Core', 3, 'shield', '#FFF1F2', '#E11D48'),
        ],
        5: [
            ('CM501PC', 'CM501PC', 'Design & Analysis of Algorithms', 'Core', 4, 'repeat', '#DBEAFE', '#2563EB'),
            ('CM502PC', 'CM502PC', 'Machine Learning', 'Core', 3, 'brain', '#F5F3FF', '#7C3AED'),
            ('CM503PC', 'CM503PC', 'Artificial Intelligence', 'Core', 3, 'sparkles', '#FFFBEB', '#D97706'),
            ('CM504PC', 'CM504PC', 'Computer Networks', 'Core', 3, 'globe', '#E0F2FE', '#0284C7'),
        ],
        6: [
            ('CM601PC', 'CM601PC', 'Deep Learning', 'Core', 3, 'brain', '#F5F3FF', '#7C3AED'),
            ('CM602PC', 'CM602PC', 'Natural Language Processing', 'Core', 3, 'message', '#ECFDF5', '#059669'),
            ('CM603PC', 'CM603PC', 'DevOps & MLOps', 'Core', 3, 'infinity', '#EFF6FF', '#1D4ED8'),
        ],
        7: [
            ('CM701PC', 'CM701PC', 'Computer Vision', 'Core', 3, 'sparkles', '#FFF1F2', '#E11D48'),
            ('CM711PE', 'CM711PE', 'Generative AI & LLM Systems', 'Elective', 3, 'brain', '#F5F3FF', '#7C3AED'),
            ('CM705PC', 'CM705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#FFFBEB', '#D97706'),
        ],
        8: [
            ('SM801MS', 'SM801MS', 'Organizational Behavior', 'Humanities', 3, 'users', '#FFFBEB', '#D97706'),
            ('CM802PC', 'CM802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#EFF6FF', '#2563EB'),
        ],
    },
    'CSD': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CS103ES', 'CS103ES', 'Programming for Problem Solving', 'Engineering Science', 3, 'code', '#EFF6FF', '#2563EB'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'Ordinary Differential Equations & Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CS206ES', 'CS206ES', 'Python Programming', 'Engineering Science', 2, 'terminal', '#FFFBEB', '#D97706'),
        ],
        3: [
            ('CD301PC', 'CD301PC', 'Probability & Statistics for Data Science', 'Core', 4, 'bar-chart', '#ECFDF5', '#059669'),
            ('CD302PC', 'CD302PC', 'Data Structures', 'Core', 3, 'git-branch', '#EFF6FF', '#2563EB'),
        ],
        4: [
            ('CD401PC', 'CD401PC', 'Database Management Systems', 'Core', 3, 'database', '#EFF6FF', '#2563EB'),
            ('CD402PC', 'CD402PC', 'Operating Systems', 'Core', 3, 'settings', '#F5F3FF', '#7C3AED'),
            ('CD403PC', 'CD403PC', 'Introduction to Data Science', 'Core', 3, 'bar-chart', '#FFF1F2', '#E11D48'),
        ],
        5: [
            ('CD501PC', 'CD501PC', 'Data Analytics', 'Core', 3, 'bar-chart', '#ECFDF5', '#059669'),
            ('CD502PC', 'CD502PC', 'Design & Analysis of Algorithms', 'Core', 4, 'repeat', '#DBEAFE', '#2563EB'),
            ('CD503PC', 'CD503PC', 'Data Mining & Warehousing', 'Core', 3, 'database', '#F5F3FF', '#7C3AED'),
        ],
        6: [
            ('CD601PC', 'CD601PC', 'Big Data Analytics (Spark)', 'Core', 3, 'layers', '#FFFBEB', '#D97706'),
            ('CD602PC', 'CD602PC', 'Machine Learning', 'Core', 3, 'brain', '#F5F3FF', '#7C3AED'),
        ],
        7: [
            ('CD701PC', 'CD701PC', 'Predictive Analytics', 'Core', 3, 'trending', '#ECFDF5', '#059669'),
            ('CD705PC', 'CD705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#FFFBEB', '#D97706'),
        ],
        8: [
            ('CD802PC', 'CD802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#EFF6FF', '#2563EB'),
        ],
    },
    'ME': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('ME103ES', 'ME103ES', 'Engineering Mechanics', 'Core', 3, 'cog', '#F8FAFC', '#475569'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'ODE and Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('ME203ES', 'ME203ES', 'Engineering Graphics', 'Core', 3, 'layers', '#FFFBEB', '#D97706'),
        ],
        3: [
            ('ME301PC', 'ME301PC', 'Kinematics of Machinery', 'Core', 3, 'cog', '#F8FAFC', '#475569'),
            ('ME302PC', 'ME302PC', 'Thermodynamics', 'Core', 4, 'activity', '#FFF1F2', '#E11D48'),
            ('ME303PC', 'ME303PC', 'Fluid Mechanics & Hydraulic Machines', 'Core', 3, 'layers', '#E0F2FE', '#0284C7'),
        ],
        4: [
            ('ME401PC', 'ME401PC', 'Dynamics of Machinery', 'Core', 3, 'cog', '#F8FAFC', '#475569'),
            ('ME402PC', 'ME402PC', 'Thermal Engineering - I', 'Core', 3, 'activity', '#FFFBEB', '#D97706'),
            ('ME403PC', 'ME403PC', 'Production Technology', 'Core', 3, 'settings', '#ECFDF5', '#059669'),
        ],
        5: [
            ('ME501PC', 'ME501PC', 'Design of Machine Members - I', 'Core', 3, 'cog', '#EFF6FF', '#2563EB'),
            ('ME502PC', 'ME502PC', 'Heat Transfer', 'Core', 4, 'activity', '#FFF1F2', '#E11D48'),
            ('ME503PC', 'ME503PC', 'Metrology & Machine Tools', 'Core', 3, 'sliders', '#F8FAFC', '#475569'),
        ],
        6: [
            ('ME601PC', 'ME601PC', 'CAD / CAM', 'Core', 3, 'layers', '#F5F3FF', '#7C3AED'),
            ('ME602PC', 'ME602PC', 'Design of Machine Members - II', 'Core', 3, 'cog', '#EFF6FF', '#2563EB'),
        ],
        7: [
            ('ME701PC', 'ME701PC', 'Robotics & Automation', 'Core', 3, 'cpu', '#ECFDF5', '#059669'),
            ('ME705PC', 'ME705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#FFFBEB', '#D97706'),
        ],
        8: [
            ('ME802PC', 'ME802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#EFF6FF', '#2563EB'),
        ],
    },
    'CE': {
        1: [
            ('MA101BS', 'MA101BS', 'Matrices and Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CE103ES', 'CE103ES', 'Engineering Mechanics', 'Core', 3, 'compass', '#FEF3C7', '#B45309'),
        ],
        2: [
            ('MA201BS', 'MA201BS', 'ODE and Vector Calculus', 'Basic Science', 4, 'sigma', '#EEF2FF', '#4F46E5'),
            ('CE204PC', 'CE204PC', 'Surveying and Geomatics', 'Core', 3, 'compass', '#ECFDF5', '#059669'),
        ],
        3: [
            ('CE301PC', 'CE301PC', 'Strength of Materials - I', 'Core', 4, 'layers', '#FEF3C7', '#B45309'),
            ('CE302PC', 'CE302PC', 'Fluid Mechanics', 'Core', 3, 'activity', '#E0F2FE', '#0284C7'),
            ('CE303PC', 'CE303PC', 'Engineering Geology', 'Core', 3, 'compass', '#ECFDF5', '#059669'),
        ],
        4: [
            ('CE401PC', 'CE401PC', 'Structural Analysis - I', 'Core', 3, 'layers', '#EFF6FF', '#2563EB'),
            ('CE402PC', 'CE402PC', 'Concrete Technology', 'Core', 3, 'shield', '#F8FAFC', '#475569'),
            ('CE403PC', 'CE403PC', 'Strength of Materials - II', 'Core', 3, 'compass', '#FEF3C7', '#B45309'),
        ],
        5: [
            ('CE501PC', 'CE501PC', 'Design of Reinforced Concrete Structures', 'Core', 4, 'layers', '#FEF3C7', '#B45309'),
            ('CE502PC', 'CE502PC', 'Geotechnical Engineering', 'Core', 3, 'compass', '#ECFDF5', '#059669'),
            ('CE503PC', 'CE503PC', 'Transportation Engineering', 'Core', 3, 'globe', '#EFF6FF', '#2563EB'),
        ],
        6: [
            ('CE601PC', 'CE601PC', 'Environmental Engineering', 'Core', 3, 'flask', '#ECFDF5', '#059669'),
            ('CE602PC', 'CE602PC', 'Hydrology & Water Resources', 'Core', 3, 'activity', '#E0F2FE', '#0284C7'),
        ],
        7: [
            ('CE701PC', 'CE701PC', 'Estimation, Costing & Valuation', 'Core', 3, 'bar-chart', '#FFFBEB', '#D97706'),
            ('CE705PC', 'CE705PC', 'Project Stage - I', 'Lab', 3, 'layers', '#EFF6FF', '#2563EB'),
        ],
        8: [
            ('CE802PC', 'CE802PC', 'Project Stage - II & Seminar', 'Lab', 11, 'award', '#EFF6FF', '#2563EB'),
        ],
    },
}


# Detailed authentic JNTUH R22 5-unit syllabus + MCQs + Descriptive + Question Bank for flagship subjects
FLAGSHIP_CONTENT = {
    'Computer Networks': {
        'overview': 'Covers layered network architectures (OSI & TCP/IP), Data Link error/flow control, IPv4/IPv6 routing & congestion control, TCP/UDP transport, and Internet application protocols.',
        'units': [
            (1, 'Introduction & Physical Layer', ['Network hardware & software', 'OSI and TCP/IP reference models', 'Guided media (Twisted pair, Coaxial, Fiber)', 'Wireless transmission', 'Switching techniques'], 'Foundations of data communication, layered architectures, and transmission media.'),
            (2, 'Data Link Layer & MAC Sublayer', ['Framing & error detection (CRC, Hamming)', 'Sliding window protocols (Stop-and-Wait, Go-Back-N, SR)', 'ALOHA, CSMA/CD & CSMA/CA', 'Ethernet (IEEE 802.3) & Wi-Fi (802.11)', 'Bluetooth & bridges'], 'Reliable frame delivery, error control, and shared channel access protocols.'),
            (3, 'Network Layer & Routing', ['Store-and-forward packet switching', 'Distance Vector & Link State routing', 'Congestion control algorithms', 'IPv4 addressing, CIDR & subnetting', 'IPv6, ARP & RARP'], 'End-to-end packet forwarding, routing algorithms, and IP addressing.'),
            (4, 'Transport Layer', ['Transport service & sockets', 'Three-way handshake & connection release', 'Flow control & sliding window', 'UDP header & use cases', 'TCP segment format & congestion control'], 'Process-to-process reliable/unreliable delivery via TCP and UDP.'),
            (5, 'Application Layer', ['Domain Name System (DNS)', 'SMTP, POP3 & IMAP email protocols', 'HTTP/HTTPS & World Wide Web', 'FTP & SNMP', 'Basics of network security & cryptography'], 'User-facing network protocols powering modern web and messaging.'),
        ],
        'quiz_mcqs': [
            (1, 'Which layer of the OSI reference model is responsible for logical addressing (IP) and routing packets across networks?', ['Data Link Layer', 'Network Layer', 'Transport Layer', 'Session Layer'], 1, 'The Network Layer handles logical IP addressing, packet forwarding, and routing algorithms across heterogeneous networks.'),
            (2, 'In the CRC error-detection method, what mathematical operation is performed instead of standard binary subtraction?', ['Logical AND', 'Modulo-2 division (XOR)', 'Two’s complement addition', 'Bitwise shift-right'], 1, 'CRC uses modulo-2 polynomial division where both addition and subtraction are bitwise XOR without carries or borrows.'),
            (2, 'Which multiple-access protocol is used in classic wired Ethernet (IEEE 802.3) to resolve collisions?', ['CSMA/CA', 'Token Ring', 'CSMA/CD', 'Pure ALOHA'], 2, 'Wired Ethernet uses CSMA/CD (Collision Detection) to abort colliding transmissions and apply binary exponential backoff.'),
            (3, 'A subnet mask of /26 in IPv4 leaves how many usable host IP addresses per subnet?', ['64', '62', '30', '126'], 1, 'With /26, 32 − 26 = 6 host bits exist: 2^6 − 2 = 62 usable host addresses (excluding network and broadcast).'),
            (3, 'Dijkstra’s shortest path algorithm is the core computation inside which routing protocol?', ['RIP (Distance Vector)', 'OSPF (Link State)', 'BGP (Path Vector)', 'ARP'], 1, 'OSPF broadcasts link-state advertisements to build the topology map and runs Dijkstra’s SPF algorithm.'),
            (4, 'Which sequence correctly represents the TCP three-way handshake?', ['SYN → ACK → FIN', 'SYN → SYN-ACK → ACK', 'ACK → SYN → SYN-ACK', 'CONNECT → OK → DATA'], 1, 'TCP establishes a full-duplex connection via SYN (client), SYN-ACK (server), and ACK (client).'),
            (4, 'Which transport layer protocol is connectionless, has an 8-byte header, and is preferred for DNS queries and live voice streaming?', ['TCP', 'SCTP', 'UDP', 'ICMP'], 2, 'UDP provides low-overhead, connectionless best-effort delivery with a compact 8-byte header.'),
            (5, 'Which default port number is used by HTTPS (HTTP over TLS)?', ['80', '21', '443', '53'], 2, 'HTTPS runs over TCP port 443, whereas plain HTTP uses 80, FTP control uses 21, and DNS uses 53.'),
            (5, 'What is the primary purpose of DNS (Domain Name System)?', ['Encrypt HTTP packets', 'Translate domain names into IP addresses', 'Assign dynamic IP addresses to hosts', 'Detect frame collisions'], 1, 'DNS resolves human-readable domain names (like gniindia.org) into IPv4/IPv6 addresses.'),
            (4, 'During TCP congestion control, after a triple duplicate ACK event (Fast Recovery), Reno reduces cwnd to:', ['1 MSS immediately', 'Half of current cwnd (ssthresh = cwnd/2)', 'Zero', 'Double of ssthresh'], 1, 'TCP Reno enters Fast Recovery on 3 duplicate ACKs, halving cwnd instead of dropping all the way to 1 MSS.'),
        ],
        'exam_short': [
            (1, 'Compare the OSI 7-layer model with the TCP/IP 4-layer model and list two protocols at each TCP/IP layer.', 'OSI has 7 layers (Physical, Data Link, Network, Transport, Session, Presentation, Application) and is a conceptual reference model. TCP/IP combines Session/Presentation into Application and Physical/Data Link into Network Access (4 layers: Network Access, Internet, Transport, Application). Protocols: Ethernet/Wi-Fi, IP/ICMP, TCP/UDP, HTTP/DNS/SMTP.', ['osi', 'tcp/ip', 'layer', 'application', 'transport', 'internet', 'http', 'tcp', 'ip'], 5),
            (3, 'Explain the difference between Distance Vector routing and Link State routing, including the count-to-infinity problem.', 'Distance Vector (RIP) shares the whole routing table periodically with neighbors using Bellman-Ford and suffers from slow convergence and count-to-infinity (mitigated by split horizon/poison reverse). Link State (OSPF) floods link cost updates to all routers and computes shortest paths locally using Dijkstra’s algorithm with fast convergence.', ['distance vector', 'link state', 'bellman', 'dijkstra', 'count-to-infinity', 'rip', 'ospf'], 5),
        ],
        'question_bank': [
            (1, 'Explain the OSI Reference Model with a neat layered overview and functions of each layer.', 'The OSI (Open Systems Interconnection) model divides network communication into 7 layers: Physical (raw bits, cables, modulation), Data Link (framing, MAC addressing, CRC error detection, sliding window), Network (IP logical addressing, routing, congestion control), Transport (process-to-process delivery, TCP/UDP, flow control), Session (dialog control, synchronization), Presentation (translation, encryption, compression), and Application (HTTP, DNS, SMTP, FTP).', '**Core Idea:** 7-layer blueprint separating hardware signaling from user apps.\n\n**Mnemonic (Bottom→Top):** Please Do Not Throw Sausage Pizza Away.\n- **L1–L3:** Bits → Frames → Packets.\n- **L4–L7:** Segments → Sessions → Formats → Services.', 10, 'Easy'),
            (2, 'Describe Sliding Window Protocols (Go-Back-N vs Selective Repeat) with efficiency.', 'Sliding Window protocols allow a sender to transmit multiple frames before waiting for an ACK. Go-Back-N uses sender window size N and receiver window 1; on a lost frame, all subsequent frames must be retransmitted. Selective Repeat keeps receiver window size N to buffer out-of-order frames and only retransmits the damaged/missing frame, saving bandwidth at higher buffer cost.', '**Key Contrast:** GBN discards out-of-order frames (receiver W=1); Selective Repeat buffers them (W=N).\n- **Max seq numbers:** GBN needs N+1; SR needs 2N.\n- **Best for:** High-error / high-delay links → Selective Repeat.', 10, 'Medium'),
            (3, 'Explain IPv4 Subnetting and CIDR notation with an example.', 'CIDR (Classless Inter-Domain Routing) replaces rigid A/B/C classes with prefix notation `/n` indicating network bits. For example, splitting `192.168.10.0/24` into 4 subnets borrows 2 bits to make `/26` subnets (64 addresses each, 62 usable hosts): `.0–.63`, `.64–.127`, `.128–.191`, `.192–.255`.', '**Quick Formula:** Subnets = 2^(borrowed bits); Usable Hosts = 2^(host bits) − 2.\n- Subtract 2 for Network ID and Broadcast ID.', 10, 'Medium'),
            (4, 'Explain TCP Congestion Control (Slow Start, Congestion Avoidance, Fast Retransmit).', 'TCP dynamically adjusts `cwnd` (congestion window): Slow Start doubles `cwnd` every RTT until `ssthresh`. Congestion Avoidance grows linearly (+1 MSS/RTT). Three duplicate ACKs trigger Fast Retransmit & Fast Recovery (`ssthresh = cwnd/2`, `cwnd = ssthresh`), while a full timeout resets `cwnd = 1 MSS`.', '**Phases:** Slow Start (exponential) → Congestion Avoidance (linear AIMD) → Fast Recovery (halves on 3 dup ACKs) / Timeout (resets to 1 MSS).', 10, 'Hard'),
        ],
    },

    'Design & Analysis of Algorithms': {
        'overview': 'Covers asymptotic analysis, divide-and-conquer, greedy strategy, dynamic programming, backtracking, branch-and-bound, and NP-completeness theory.',
        'units': [
            (1, 'Introduction & Divide and Conquer', ['Space & time complexity analysis', 'Asymptotic notations (O, Ω, Θ)', 'Binary search & Merge sort', 'Quick sort & recurrence relations', 'Strassen’s matrix multiplication'], 'Measuring algorithm efficiency and solving subproblems recursively.'),
            (2, 'Disjoint Sets & Greedy Method', ['Union-Find with path compression', 'Fractional Knapsack problem', 'Job sequencing with deadlines', 'Minimum Spanning Trees (Prim’s & Kruskal’s)', 'Single-source shortest paths (Dijkstra’s)'], 'Making locally optimal choices that yield global optima.'),
            (3, 'Dynamic Programming', ['Principle of optimality', '0/1 Knapsack problem', 'Optimal Binary Search Trees (OBST)', 'Matrix chain multiplication', 'Floyd-Warshall & Traveling Salesperson'], 'Solving overlapping subproblems using memoization and tabulation.'),
            (4, 'Backtracking', ['State space tree & bounding functions', 'n-Queens problem', 'Sum of subsets problem', 'Graph m-coloring', 'Hamiltonian cycles'], 'Systematic depth-first search with constraint pruning.'),
            (5, 'Branch & Bound and NP-Hard/NP-Complete', ['FIFO, LIFO & LC Branch and Bound', '0/1 Knapsack & TSP via B&B', 'Deterministic vs non-deterministic algorithms', 'Classes P, NP, NP-Hard & NP-Complete', 'Cook’s theorem'], 'Optimization via lower bounds and computational intractability classes.'),
        ],
        'quiz_mcqs': [
            (1, 'What is the worst-case time complexity of Merge Sort on an array of n elements?', ['O(n²)', 'O(n log n)', 'O(n)', 'O(log n)'], 1, 'Merge Sort always splits the array in half (log n levels) and merges in O(n) per level, yielding Θ(n log n) in best, average, and worst cases.'),
            (1, 'Strassen’s matrix multiplication reduces the number of recursive multiplications for two 2×2 matrices from 8 to:', ['6', '7', '5', '4'], 1, 'Strassen uses 7 multiplications instead of 8, improving complexity from O(n³) to O(n^2.81).'),
            (2, 'Which algorithm finds the Minimum Spanning Tree by repeatedly picking the lowest-weight edge that does not form a cycle?', ['Prim’s Algorithm', 'Kruskal’s Algorithm', 'Dijkstra’s Algorithm', 'Bellman-Ford'], 1, 'Kruskal’s sorts all edges by weight and adds each edge that connects disjoint components (via Union-Find).'),
            (2, 'The Greedy strategy gives an optimal solution for which knapsack variant?', ['0/1 Knapsack', 'Fractional Knapsack', 'Bounded Integer Knapsack', 'Multi-dimensional Knapsack'], 1, 'When items can be divided, picking highest value/weight ratio greedily is provably optimal; 0/1 Knapsack requires DP.'),
            (3, 'What is the time complexity of the Floyd-Warshall all-pairs shortest path algorithm for V vertices?', ['O(V²)', 'O(V³)', 'O(E log V)', 'O(V log V)'], 1, 'Floyd-Warshall runs three nested loops over all V vertices: O(V³) time and O(V²) space.'),
            (3, 'Which property distinguishes Dynamic Programming from Divide and Conquer?', ['No recursion used', 'Overlapping subproblems stored in a table', 'Always runs in O(n)', 'Greedy choice property'], 1, 'DP solves overlapping subproblems once and caches their results to prevent exponential recomputation.'),
            (4, 'In the 4-Queens backtracking problem, how many distinct valid solutions exist?', ['1', '2', '4', '8'], 1, 'The 4-Queens board has exactly 2 distinct solutions (mirror images of each other).'),
            (5, 'Which theorem first proved that SAT (Boolean Satisfiability) is NP-Complete?', ['Master Theorem', 'Cook’s Theorem', 'Bayes’ Theorem', 'Hall’s Marriage Theorem'], 1, 'Stephen Cook proved in 1971 that every problem in NP reduces in polynomial time to SAT.'),
            (5, 'Least-Cost (LC) Branch and Bound selects the next live node to expand using:', ['Queue (FIFO)', 'Stack (LIFO)', 'Priority queue / minimum cost bound', 'Random selection'], 2, 'LC Branch and Bound ranks live nodes by their estimated lower-bound cost ĉ(x) to reach the optimum faster.'),
            (1, 'According to the Master Theorem, T(n) = 2T(n/2) + n solves to:', ['Θ(n)', 'Θ(n log n)', 'Θ(n²)', 'Θ(log n)'], 1, 'a=2, b=2, n^(log_b a) = n^1 matches f(n) = n → Case 2 gives Θ(n log n).'),
        ],
        'exam_short': [
            (2, 'Differentiate between Greedy Method and Dynamic Programming with one example each.', 'Greedy makes a single irrevocable locally optimal choice at each step (e.g., Kruskal’s MST, Fractional Knapsack) without reconsidering past choices. Dynamic Programming solves all overlapping subproblems bottom-up or via memoization and chooses globally optimal combinations (e.g., 0/1 Knapsack, Matrix Chain Multiplication).', ['greedy', 'dynamic', 'overlapping', 'local', 'global', 'knapsack', 'memoization'], 5),
            (5, 'Define P, NP, NP-Hard, and NP-Complete classes briefly.', 'P contains decision problems solvable in polynomial time deterministically. NP contains problems whose solutions are verifiable in polynomial time. NP-Hard problems are at least as hard as every problem in NP (not necessarily in NP). NP-Complete = NP ∩ NP-Hard (e.g., SAT, 3-SAT, Clique, TSP decision version).', ['p', 'np', 'np-hard', 'np-complete', 'polynomial', 'verify', 'sat'], 5),
        ],
        'question_bank': [
            (1, 'State and apply the Master Theorem to solve recurrence relations.', 'For T(n) = aT(n/b) + f(n), compare f(n) with n^(log_b a): Case 1 gives Θ(n^(log_b a)) if f(n) is polynomially smaller; Case 2 gives Θ(n^(log_b a) log n) if equal; Case 3 gives Θ(f(n)) if polynomially larger with regularity condition.', '**3 Cases:** Compare f(n) vs n^(log_b a) — smaller → leaf dominates; equal → multiply by log n; bigger → root dominates.', 10, 'Medium'),
            (3, 'Solve the 0/1 Knapsack problem using Dynamic Programming recurrence.', 'Define V[i][w] as max profit using first i items with capacity w. If w_i > w: V[i][w] = V[i−1][w]; else max(V[i−1][w], p_i + V[i−1][w−w_i]). Table takes O(nW) time and space, and backtracking marks selected items.', '**Core Formula:** `max(exclude, profit_i + best(capacity - weight_i))`. Time: O(nW) pseudo-polynomial.', 10, 'Medium'),
            (4, 'Explain the n-Queens problem using Backtracking with state space tree.', 'Place one queen per row ensuring no two share column or diagonal (`|col_i - col_j| != |row_i - row_j|`). Whenever a partial placement violates constraints, prune the entire subtree and backtrack to try the next column.', '**Bounding Check:** Same column (`c[i]==c[k]`) OR same diagonal (`|i-k| == |c[i]-c[k]|`).', 10, 'Easy'),
        ],
    },

    'Data Analytics': {
        'overview': 'Data management, statistical inference, regression, classification, clustering, time-series forecasting, and visual analytics under JNTUH R22 PE-I.',
        'units': [
            (1, 'Data Management & Quality', ['Data analytics lifecycle', 'Data sources (Sensors, Logs, APIs)', 'Noise, outliers & missing values', 'Data cleaning & transformation', 'Data architecture design'], 'Preparing clean, reliable datasets for analytical modeling.'),
            (2, 'Statistical Analysis & Hypothesis Testing', ['Descriptive statistics (Mean, Median, Variance)', 'Probability distributions', 'Sampling & confidence intervals', 'Parametric tests (t-test, ANOVA)', 'Non-parametric tests (Chi-square)'], 'Drawing statistically valid inferences from sample data.'),
            (3, 'Predictive Modeling & Classification', ['Linear & Logistic Regression', 'Decision Trees (ID3/CART)', 'Naive Bayes Classifier', 'k-NN classification', 'Confusion matrix, Precision, Recall, F1 & ROC-AUC'], 'Building and evaluating supervised predictive models.'),
            (4, 'Clustering & Association Rules', ['k-Means & Hierarchical clustering', 'Elbow method & Silhouette score', 'Apriori algorithm (Support, Confidence, Lift)', 'PCA dimensionality reduction', 'NoSQL & scalable analytics'], 'Discovering hidden groups and co-occurrence patterns.'),
            (5, 'Data Visualization & Dashboards', ['Principles of effective visualization', 'Pixel, geometric & icon-based techniques', 'Hierarchical visualizations (Treemaps)', 'KPI dashboard design', 'Storytelling with charts'], 'Communicating insights clearly to stakeholders.'),
        ],
        'quiz_mcqs': [
            (1, 'Which phase of the Data Analytics Lifecycle involves handling missing values, outliers, and duplicate records?', ['Operationalize', 'Data Preparation', 'Discovery', 'Model Building'], 1, 'Data Preparation (ETL/cleaning) resolves noise, missing fields, duplicates, and schema mismatches prior to modeling.'),
            (2, 'In hypothesis testing, a p-value smaller than α = 0.05 indicates:', ['Fail to reject the null hypothesis', 'Reject the null hypothesis at 95% confidence', 'Data is invalid', 'Increase sample size to zero'], 1, 'When p < α, the observed effect is statistically unlikely under H₀, so we reject H₀.'),
            (3, 'Which evaluation metric is MOST informative when a dataset is heavily class-imbalanced (e.g., 1% fraud)?', ['Raw Accuracy', 'F1-Score / PR-AUC', 'Mean Squared Error', 'R-Squared'], 1, 'High accuracy can be misleading on imbalanced classes; F1-Score balances Precision and Recall.'),
            (3, 'Logistic Regression predicts what type of output value?', ['Unbounded continuous price', 'Class probability between 0 and 1', 'Cluster centroid ID', 'Frequent itemset count'], 1, 'Logistic Regression passes a linear combination through the sigmoid function to output probability ∈ (0, 1).'),
            (4, 'In the Apriori algorithm, Lift(A → B) > 1 means:', ['A and B are independent', 'A and B occur together more often than chance', 'B never occurs with A', 'Support is zero'], 1, 'Lift = Confidence(A→B) / Support(B). Values > 1 show positive association.'),
            (4, 'Which method selects the optimal k in k-Means clustering by plotting within-cluster sum of squares (WCSS)?', ['Gradient Descent', 'Elbow Method', 'Backpropagation', 'Chi-square Test'], 1, 'The Elbow point shows where adding another cluster yields diminishing reduction in WCSS.'),
            (4, 'Principal Component Analysis (PCA) is primarily used for:', ['Oversampling minority classes', 'Dimensionality reduction preserving variance', 'Encrypting datasets', 'SQL indexing'], 1, 'PCA projects correlated features onto orthogonal principal components capturing maximum variance.'),
            (5, 'Which visualization type best represents part-to-whole hierarchical proportions simultaneously?', ['Scatter plot', 'Treemap', 'Line chart', 'Histogram'], 1, 'Treemaps display nested hierarchies as proportionally sized rectangles.'),
        ],
        'exam_short': [
            (3, 'Define Precision, Recall, and F1-Score in binary classification.', 'Precision = TP/(TP+FP) measures how many predicted positives are actually positive. Recall = TP/(TP+FN) measures how many actual positives were caught. F1-Score = 2×(Precision×Recall)/(Precision+Recall) is their harmonic mean.', ['precision', 'recall', 'f1', 'tp', 'fp', 'fn'], 5),
            (4, 'Explain Support, Confidence, and Lift in Association Rule Mining.', 'Support(A→B) = P(A∪B) shows rule frequency. Confidence(A→B) = P(B|A) measures conditional reliability. Lift = P(B|A)/P(B) checks whether A and B occur together more than independent chance.', ['support', 'confidence', 'lift', 'apriori', 'itemset'], 5),
        ],
        'question_bank': [
            (1, 'Describe the 6 phases of the Data Analytics Lifecycle.', 'The 6 phases are: (1) Discovery (frame business question & resources), (2) Data Preparation (ETL, clean outliers, transform), (3) Model Planning (EDA, select algorithms), (4) Model Building (train/validate models), (5) Communicate Results (KPIs, visual storytelling), and (6) Operationalize (deploy, monitor drift).', '**6 Phases:** Discovery → Prep → Plan → Build → Communicate → Operationalize (iterative loop).', 10, 'Easy'),
            (4, 'Explain the Apriori algorithm with an example of pruning.', 'Apriori exploits the anti-monotonicity property: every subset of a frequent itemset must also be frequent. It iteratively generates candidate k-itemsets, scans transactions to count support, prunes infrequent subsets, and generates strong association rules exceeding minimum confidence.', '**Golden Rule:** If `{Milk}` is rare, `{Milk, Bread}` cannot be frequent — prune early!', 10, 'Medium'),
        ],
    },

    'DevOps': {
        'overview': 'Agile delivery, DevOps lifecycle, Git workflows, Jenkins CI/CD pipelines, Infrastructure as Code, automated testing with Selenium, Docker & Ansible.',
        'units': [
            (1, 'Introduction to DevOps & Agile', ['Agile, Scrum & Kanban', 'DevOps & ITIL alignment', 'Continuous Delivery & Release management', 'Delivery pipeline & bottlenecks', 'DevOps culture'], 'Bridging development and operations for fast, reliable software delivery.'),
            (2, 'DevOps Lifecycle & Architecture', ['Continuous Integration & Continuous Testing', 'Monolithic vs Microservices architecture', 'Separation of concerns', 'Database migration handling', 'Resilience & observability'], 'Architecting scalable systems suited to frequent releases.'),
            (3, 'Source Code Management & Git', ['Need for version control', 'Git branching & pull request model', 'GitHub, GitLab & Gerrit', 'Code reviews & merge strategies', 'Shared authentication & hooks'], 'Collaborative code management enabling traceable deployments.'),
            (4, 'Build Systems & Jenkins CI/CD', ['Maven / Gradle / npm builds', 'Jenkins master-agent architecture', 'Plugins, triggers & webhooks', 'Job chaining & Jenkinsfile pipelines', 'Code quality gates (SonarQube)'], 'Automating build, test, and artifact checks on every commit.'),
            (5, 'Testing Automation & Deployment', ['Selenium automated testing', 'TDD (Test-Driven Development)', 'Virtualization vs Containers (Docker)', 'Configuration Management (Ansible, Puppet, Chef)', 'Continuous Deployment strategies'], 'Containerized, repeatable infrastructure and zero-downtime releases.'),
        ],
        'quiz_mcqs': [
            (1, 'What is the primary difference between Continuous Delivery and Continuous Deployment?', ['Delivery skips testing', 'Continuous Deployment automatically releases to production without manual approval', 'Delivery only works in Java', 'Deployment uses no version control'], 1, 'Continuous Delivery keeps code production-ready with a manual release gate; Continuous Deployment automates the prod release too.'),
            (2, 'Which architectural style decomposes a system into small independently deployable services?', ['Monolithic', 'Microservices', 'Mainframe Batch', 'Waterfall'], 1, 'Microservices allow teams to build, test, scale, and deploy individual business capabilities independently.'),
            (3, 'Which Git command downloads remote commits AND merges them into the current branch?', ['git clone', 'git pull', 'git push', 'git stash'], 1, '`git pull` performs `git fetch` followed by `git merge` (or rebase with `--rebase`).'),
            (4, 'In Jenkins, a declarative CI/CD pipeline is typically stored in version control as a file named:', ['Dockerfile', 'Jenkinsfile', 'Makefile', 'pipeline.yml'], 1, '`Jenkinsfile` keeps pipeline stages as code right alongside application source code.'),
            (4, 'Which tool is commonly integrated in CI pipelines for static code analysis and detecting bugs/vulnerabilities?', ['SonarQube', 'VirtualBox', 'Wireshark', 'Nginx'], 0, 'SonarQube runs automated quality gates measuring code smells, coverage, and security hotspots.'),
            (5, 'Unlike full Virtual Machines, Docker containers share what with the host machine?', ['Guest Operating System', 'Host OS Kernel', 'GPU BIOS', 'Browser Cache'], 1, 'Containers isolate processes using namespaces & cgroups while sharing the host kernel, making them lightweight and fast.'),
            (5, 'Which configuration management tool is famously agentless and connects to servers via SSH using YAML playbooks?', ['Puppet', 'Chef', 'Ansible', 'SaltStack'], 2, 'Ansible requires no agent on managed nodes — it pushes idempotent YAML playbooks over SSH.'),
            (5, 'Which open-source framework automates web browser functional testing across Chrome, Firefox, and Edge?', ['Docker', 'Selenium', 'Jenkins', 'Terraform'], 1, 'Selenium WebDriver drives real browsers to validate UI workflows automatically.'),
        ],
        'exam_short': [
            (4, 'Explain the stages of a typical Jenkins CI/CD pipeline.', '1) Checkout code from Git on webhook trigger, 2) Build & compile dependencies, 3) Run automated unit/integration tests & SonarQube scan, 4) Package Docker image & push to registry, 5) Deploy to staging/production with health checks.', ['git', 'build', 'test', 'jenkins', 'deploy', 'docker', 'webhook'], 5),
            (5, 'Compare Docker Containers with Virtual Machines.', 'VMs include a full guest OS atop a hypervisor (gigabytes, slower boot, strong OS isolation). Containers package app + runtime sharing the host OS kernel (megabytes, millisecond startup, ideal for microservices & CI/CD).', ['docker', 'container', 'vm', 'hypervisor', 'kernel', 'lightweight'], 5),
        ],
        'question_bank': [
            (1, 'Explain the DevOps Lifecycle (7 Cs / Infinity Loop) and its benefits.', 'The DevOps infinity loop covers Continuous Plan, Code, Build, Test, Release, Deploy, Operate, and Monitor. Benefits include shorter lead times, lower deployment failure rates, rapid feedback loops, and seamless developer-operations collaboration.', '**Memory Trick:** Plan → Code → Build → Test → Release → Deploy → Operate → Monitor (repeat continuously).', 10, 'Easy'),
            (5, 'Compare Configuration Management tools: Ansible, Puppet, and Chef.', 'Ansible is agentless (SSH + YAML playbooks, push-based, low learning curve). Puppet uses a master-agent pull model with declarative DSL. Chef uses Ruby-based cookbooks/recipes with client-server pull model.', '**Quick Pick:** Ansible = YAML + Agentless + Push; Puppet = DSL + Pull; Chef = Ruby + Pull.', 10, 'Medium'),
        ],
    },

    'DBMS': {
        'overview': 'Relational databases, ER modeling, SQL, relational algebra, normalization (1NF–BCNF), transactions, ACID properties, concurrency control, and B+ tree indexing.',
        'units': [
            (1, 'Database Fundamentals & ER Model', ['File systems vs DBMS', 'Three-schema architecture & data independence', 'ER diagrams, entities & cardinalities', 'Weak entities & ISA hierarchies', 'Converting ER to tables'], 'Conceptual modeling and architectural foundations of DBMS.'),
            (2, 'Relational Algebra, Calculus & SQL', ['Relational algebra operators (σ, π, ⋈)', 'SQL DDL, DML & DCL', 'Joins, subqueries & GROUP BY/HAVING', 'Views, triggers & integrity constraints', 'Tuple & domain relational calculus'], 'Querying and constraining relational schemas declaratively.'),
            (3, 'Schema Refinement & Normalization', ['Data anomalies (Insert, Update, Delete)', 'Functional dependencies & closures', '1NF, 2NF, 3NF & BCNF', 'Lossless join & dependency preservation', '4NF & multivalued dependencies'], 'Eliminating redundancy systematically without losing facts.'),
            (4, 'Transactions & Concurrency Control', ['ACID properties', 'Transaction states & schedules', 'Conflict & view serializability', 'Two-Phase Locking (2PL) & deadlocks', 'Log-based recovery & checkpoints'], 'Safe concurrent execution and crash recovery guarantees.'),
            (5, 'Storage, Indexing & File Organization', ['Magnetic disk & buffer management', 'Primary, clustering & secondary indexes', 'B-Trees and B+ Trees', 'Static & dynamic hashing', 'Query processing basics'], 'Optimizing physical disk I/O and fast record lookup.'),
        ],
        'quiz_mcqs': [
            (1, 'Which level of the Three-Schema Architecture describes how data is physically stored on disk blocks?', ['External Schema', 'Conceptual Schema', 'Internal (Physical) Schema', 'View Schema'], 2, 'The Internal Schema maps logical records to actual file organizations, indexes, and byte layouts on storage.'),
            (2, 'Which SQL clause is used to filter aggregated groups AFTER `GROUP BY` executes?', ['WHERE', 'HAVING', 'ORDER BY', 'DISTINCT'], 1, '`WHERE` filters individual rows before grouping; `HAVING` filters groups after aggregation.'),
            (3, 'A relation in 2NF has NO:', ['Primary key', 'Partial functional dependency on a composite key', 'Foreign keys', 'Atomic attributes'], 1, '2NF requires 1NF plus elimination of non-prime attributes depending only on part of a candidate key.'),
            (3, 'Which normal form requires that for every non-trivial FD X → Y, X must be a superkey?', ['1NF', '2NF', '3NF', 'BCNF'], 3, 'BCNF (Boyce-Codd Normal Form) is strictly stronger than 3NF: every determinant must be a superkey.'),
            (4, 'What does the “I” in ACID transaction properties stand for?', ['Integrity', 'Isolation', 'Indexing', 'Immutability'], 1, 'Isolation ensures concurrent transactions do not expose intermediate uncommitted states to each other.'),
            (4, 'Strict Two-Phase Locking (Strict 2PL) holds all exclusive locks until:', ['The next SELECT query', 'Transaction commit or abort', 'Buffer flush only', 'Schema alteration'], 1, 'Holding exclusive locks until commit/abort guarantees cascadeless, recoverable, conflict-serializable schedules.'),
            (5, 'Why are B+ Trees preferred over standard B-Trees for database range queries?', ['No root node exists', 'All records sit in linked leaf nodes enabling fast sequential scans', 'Uses zero disk I/O', 'Cannot be balanced'], 1, 'B+ Tree leaves store data pointers in a sorted doubly linked list, turning range scans into linear traversal.'),
            (2, 'Which SQL operation removes a table structure AND all its rows permanently from the database?', ['DELETE FROM tbl', 'DROP TABLE tbl', 'TRUNCATE TABLE tbl', 'ALTER TABLE tbl'], 1, '`DROP` removes both data and table definition (DDL); `TRUNCATE` clears rows while keeping the schema.'),
        ],
        'exam_short': [
            (4, 'Explain ACID properties of a database transaction.', 'Atomicity (all-or-nothing), Consistency (preserves integrity constraints before/after), Isolation (concurrent executions appear serial), Durability (committed changes survive crashes via logs).', ['atomicity', 'consistency', 'isolation', 'durability', 'commit', 'crash'], 5),
            (3, 'Distinguish between 3NF and BCNF with the rule for X → Y.', 'In 3NF, for every non-trivial FD X→Y, either X is a superkey OR Y is a prime attribute. In BCNF, X MUST always be a superkey. BCNF eliminates all FD redundancy but may sacrifice dependency preservation.', ['3nf', 'bcnf', 'superkey', 'prime', 'functional dependency'], 5),
        ],
        'question_bank': [
            (3, 'Explain Normalization from 1NF through BCNF with examples.', '1NF ensures atomic single-valued cells. 2NF removes partial dependencies on composite keys. 3NF removes transitive dependencies (A→B→C). BCNF ensures every determinant of a non-trivial FD is a superkey, ensuring minimal redundancy and lossless-join decomposition.', '**Ladder:** 1NF (atomic) → 2NF (no partial dep) → 3NF (no transitive dep) → BCNF (every LHS is superkey).', 10, 'Medium'),
            (4, 'Explain Conflict Serializability and precedence graphs.', 'Two operations conflict if they belong to different transactions, access the same item, and at least one is a Write. Draw directed edges Ti → Tj whenever Ti’s conflicting op precedes Tj’s. If the precedence graph is acyclic (a DAG), the schedule is conflict serializable.', '**Exam Shortcut:** Draw nodes T1..Tn, add arrows for RW/WR/WW conflicts; no cycle = conflict serializable!', 10, 'Medium'),
        ],
    },

    'Operating Systems': {
        'overview': 'OS architecture, process scheduling, IPC, synchronization & deadlocks, paging/virtual memory, page replacement, file systems, and disk scheduling.',
        'units': [
            (1, 'OS Overview & Process Management', ['System calls & dual-mode operation', 'Process states & PCB', 'Threads & multicore', 'CPU Scheduling (FCFS, SJF, RR, Priority)', 'Multilevel queue scheduling'], 'Managing hardware abstractions and scheduling CPU execution.'),
            (2, 'Process Synchronization & Deadlocks', ['Critical section problem & Peterson’s solution', 'Mutexes, Semaphores & Monitors', 'Producer-Consumer & Dining Philosophers', 'Deadlock conditions & Banker’s algorithm', 'Detection & recovery'], 'Coordinating concurrent processes safely without race conditions or deadlocks.'),
            (3, 'Memory Management', ['Logical vs physical addressing', 'Contiguous allocation & fragmentation', 'Paging & TLB hardware', 'Segmentation', 'Virtual memory & demand paging'], 'Isolating processes and running programs larger than physical RAM.'),
            (4, 'Page Replacement & Thrashing', ['FIFO, Optimal & LRU replacement', 'Belady’s anomaly', 'Thrashing & working-set model', 'Frame allocation strategies', 'Kernel memory allocation'], 'Minimizing page faults and keeping memory utilization healthy.'),
            (5, 'File Systems & Disk Scheduling', ['File concepts & directory structures', 'Allocation (Contiguous, Linked, Indexed)', 'Unix I/O system calls & inodes', 'Disk scheduling (FCFS, SSTF, SCAN, C-SCAN)', 'RAID & protection'], 'Persistent storage structures and minimizing disk seek latency.'),
        ],
        'quiz_mcqs': [
            (1, 'Which CPU scheduling algorithm minimizes average waiting time (provably optimal when burst times are known)?', ['FCFS', 'Round Robin', 'Shortest Job First (SJF)', 'Random'], 2, 'Running the shortest remaining burst first always produces the minimum average waiting time.'),
            (1, 'Which data structure stores a process’s PID, state, registers, program counter, and memory pointers?', ['FAT Table', 'Process Control Block (PCB)', 'Inode', 'TLB'], 1, 'The kernel saves and restores the PCB during every context switch.'),
            (2, 'Which of the following is NOT one of Coffman’s four necessary conditions for deadlock?', ['Mutual Exclusion', 'Hold and Wait', 'Preemption Allowed', 'Circular Wait'], 2, 'Deadlock requires NO preemption (resources cannot be forcibly taken away).'),
            (2, 'Banker’s Algorithm is used for which deadlock strategy?', ['Deadlock Prevention', 'Deadlock Avoidance', 'Deadlock Ignorance', 'Crash Recovery'], 1, 'Banker’s simulates granting a request and checks for a safe sequence before committing.'),
            (3, 'What hardware cache speeds up virtual-to-physical page number translation?', ['L2 Instruction Cache', 'Translation Lookaside Buffer (TLB)', 'ALU Register File', 'BIOS ROM'], 1, 'TLB caches recent page-table entries directly inside the MMU to avoid extra RAM lookups.'),
            (4, 'Which page replacement algorithm suffers from Belady’s Anomaly (more frames can cause MORE page faults)?', ['LRU', 'Optimal', 'FIFO', 'Working Set'], 2, 'FIFO does not satisfy the stack property, so increasing frames can counterintuitively increase faults.'),
            (4, 'What phenomenon happens when a system spends more time swapping pages between RAM and disk than executing instructions?', ['Starvation', 'Thrashing', 'Convoy Effect', 'Fragmentation'], 1, 'Thrashing occurs when working sets exceed available frames, driving CPU utilization sharply down.'),
            (5, 'Which disk scheduling algorithm sweeps the arm in one direction servicing requests, then returns quickly to start without servicing on the return trip?', ['FCFS', 'SSTF', 'C-SCAN', 'LOOK'], 2, 'C-SCAN (Circular SCAN) offers more uniform wait times than bidirectional SCAN.'),
        ],
        'exam_short': [
            (2, 'List the four necessary conditions for Deadlock and how to break one.', 'Mutual Exclusion, Hold and Wait, No Preemption, Circular Wait. Breaking Circular Wait by enforcing global resource ordering is the most practical prevention approach.', ['mutual exclusion', 'hold and wait', 'no preemption', 'circular wait'], 5),
            (3, 'Differentiate between Internal and External Fragmentation.', 'Internal fragmentation is wasted space INSIDE an allocated block/page (e.g., last page half empty). External fragmentation occurs when enough total free memory exists across non-contiguous gaps, solved by compaction or paging.', ['internal', 'external', 'fragmentation', 'paging', 'compaction'], 5),
        ],
        'question_bank': [
            (2, 'Explain Banker’s Algorithm for Deadlock Avoidance.', 'Maintains `Available`, `Max`, `Allocation`, and `Need = Max - Allocation`. Safety algorithm searches for an order where every process can satisfy `Need <= Available` and release its `Allocation` back to `Available`. If a full safe sequence exists, the state is Safe.', '**Formula:** `Need[i] = Max[i] - Allocation[i]`. Grant request only if resulting state has a safe sequence.', 10, 'Medium'),
            (4, 'Compare FIFO, LRU, and Optimal page replacement algorithms.', 'FIFO replaces the oldest loaded page (simple, suffers Belady’s anomaly). Optimal replaces the page unused longest in the future (benchmark only). LRU approximates Optimal using past access recency and never suffers Belady’s anomaly.', '**Exam Tip:** Always draw the frame table step-by-step and underline every Page Fault (F) vs Hit (H)!', 10, 'Easy'),
        ],
    },
}


def build_generic_units(subject_title, branch_code):
    """Create crisp, authentic-sounding 5-unit JNTUH R22 syllabus outlines for secondary subjects."""
    return [
        (1, f'Foundations of {subject_title}', [f'Introduction & scope of {subject_title}', 'Core terminology & definitions', 'Fundamental laws / mathematical models', 'Classification & historical evolution', 'Engineering applications'], f'Unit I introduces fundamental definitions, models, and core principles of {subject_title} under JNTUH R22.'),
        (2, f'Core Methods & Analysis in {subject_title}', ['Primary analytical techniques', 'Standard design rules & derivations', 'Architecture / block-level modeling', 'Worked numerical & conceptual examples', 'Trade-offs and constraints'], f'Unit II builds analytical mastery over the core mechanisms and methods used in {subject_title}.'),
        (3, f'Intermediate Systems & Algorithms', ['System architecture & workflow', 'Structured problem-solving approaches', 'Optimization techniques', 'Error / fault / performance handling', f'Case studies for {branch_code} engineers'], f'Unit III deepens design skills through systematic workflows, optimization, and practical {branch_code} case studies.'),
        (4, f'Advanced Design & Implementation', ['Real-world implementation strategies', 'Integration with adjacent systems', 'Scalability, reliability & efficiency', 'Testing, verification & validation', 'Standards & safety/quality metrics'], f'Unit IV focuses on implementation, verification, reliability, and engineering standards.'),
        (5, f'Modern Applications & Trends', ['Contemporary frameworks & tools', 'Industrial deployment patterns', 'Emerging research directions', 'Ethics, sustainability & security', 'Revision & end-semester review'], f'Unit V bridges classroom theory to modern industrial practice and emerging research in {subject_title}.'),
    ]
