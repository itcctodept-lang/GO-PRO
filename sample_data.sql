-- Sample Data for HR Recommendation System
-- Execute this after running schema.sql

-- Sample Employees
INSERT INTO gp_employees (name, email, department, current_position, hire_date, skills, annual_reviews) VALUES
(
    'Sarah Chen',
    'sarah.chen@company.com',
    'Engineering',
    'Senior Software Engineer',
    '2020-03-15',
    '[
        {"name": "Python", "level": "expert", "years": 6},
        {"name": "Machine Learning", "level": "advanced", "years": 4},
        {"name": "AWS", "level": "intermediate", "years": 3},
        {"name": "Team Leadership", "level": "intermediate", "years": 2}
    ]'::jsonb,
    '[
        {"year": 2023, "rating": 4.5, "feedback": "Excellent technical skills, shows leadership potential"},
        {"year": 2024, "rating": 4.7, "feedback": "Led ML initiative successfully, ready for next level"}
    ]'::jsonb
),
(
    'Michael Rodriguez',
    'michael.rodriguez@company.com',
    'Operations',
    'Operations Manager',
    '2019-06-01',
    '[
        {"name": "Project Management", "level": "expert", "years": 8},
        {"name": "Process Optimization", "level": "expert", "years": 7},
        {"name": "Stakeholder Management", "level": "advanced", "years": 6},
        {"name": "Budget Planning", "level": "advanced", "years": 5}
    ]'::jsonb,
    '[
        {"year": 2023, "rating": 4.3, "feedback": "Strong operational leadership"},
        {"year": 2024, "rating": 4.6, "feedback": "Improved efficiency by 30%, excellent cross-team collaboration"}
    ]'::jsonb
),
(
    'Dr. Emily Watson',
    'emily.watson@company.com',
    'R&D',
    'Research Scientist',
    '2021-01-10',
    '[
        {"name": "Data Science", "level": "expert", "years": 7},
        {"name": "Statistical Analysis", "level": "expert", "years": 8},
        {"name": "Research Methodology", "level": "expert", "years": 9},
        {"name": "Publication", "level": "advanced", "years": 6},
        {"name": "Python", "level": "advanced", "years": 5}
    ]'::jsonb,
    '[
        {"year": 2023, "rating": 4.8, "feedback": "Published 3 papers, innovative research approach"},
        {"year": 2024, "rating": 4.9, "feedback": "Leading breakthrough research, excellent mentorship"}
    ]'::jsonb
),
(
    'James Kim',
    'james.kim@company.com',
    'Engineering',
    'DevOps Engineer',
    '2021-09-20',
    '[
        {"name": "Kubernetes", "level": "expert", "years": 4},
        {"name": "Docker", "level": "expert", "years": 5},
        {"name": "CI/CD", "level": "advanced", "years": 4},
        {"name": "Terraform", "level": "advanced", "years": 3},
        {"name": "Cloud Architecture", "level": "intermediate", "years": 3}
    ]'::jsonb,
    '[
        {"year": 2023, "rating": 4.4, "feedback": "Solid technical execution"},
        {"year": 2024, "rating": 4.6, "feedback": "Improved deployment reliability significantly"}
    ]'::jsonb
),
(
    'Lisa Thompson',
    'lisa.thompson@company.com',
    'HR',
    'HR Specialist',
    '2022-02-14',
    '[
        {"name": "Talent Acquisition", "level": "advanced", "years": 5},
        {"name": "Employee Relations", "level": "advanced", "years": 6},
        {"name": "Organizational Development", "level": "intermediate", "years": 4},
        {"name": "Change Management", "level": "intermediate", "years": 3}
    ]'::jsonb,
    '[
        {"year": 2023, "rating": 4.2, "feedback": "Good performance in recruitment"},
        {"year": 2024, "rating": 4.5, "feedback": "Developed new onboarding program, strong strategic thinking"}
    ]'::jsonb
);

-- Sample Technology Positions
INSERT INTO gp_positions (title, department, domain, required_skills, description, status) VALUES
(
    'Lead ML Engineer',
    'Engineering',
    'technology',
    '[
        {"name": "Machine Learning", "level": "expert", "years": 5},
        {"name": "Python", "level": "expert", "years": 5},
        {"name": "Team Leadership", "level": "advanced", "years": 3},
        {"name": "MLOps", "level": "advanced", "years": 2}
    ]'::jsonb,
    'Lead the ML engineering team, design and implement scalable ML systems, mentor junior engineers.',
    'open'
),
(
    'Cloud Infrastructure Architect',
    'Engineering',
    'technology',
    '[
        {"name": "Cloud Architecture", "level": "expert", "years": 5},
        {"name": "Kubernetes", "level": "expert", "years": 4},
        {"name": "Terraform", "level": "advanced", "years": 3},
        {"name": "Security", "level": "advanced", "years": 3}
    ]'::jsonb,
    'Design and implement cloud infrastructure, ensure scalability and security, lead migration projects.',
    'open'
),
(
    'Senior Full Stack Developer',
    'Engineering',
    'technology',
    '[
        {"name": "React", "level": "advanced", "years": 3},
        {"name": "Node.js", "level": "advanced", "years": 3},
        {"name": "TypeScript", "level": "advanced", "years": 2},
        {"name": "Database Design", "level": "intermediate", "years": 2}
    ]'::jsonb,
    'Build and maintain web applications, collaborate with product team, mentor developers.',
    'open'
);

-- Sample Organization Positions
INSERT INTO gp_positions (title, department, domain, required_skills, description, status) VALUES
(
    'Director of Operations',
    'Operations',
    'organization',
    '[
        {"name": "Strategic Planning", "level": "expert", "years": 7},
        {"name": "Project Management", "level": "expert", "years": 8},
        {"name": "Team Leadership", "level": "expert", "years": 6},
        {"name": "Budget Management", "level": "advanced", "years": 5}
    ]'::jsonb,
    'Oversee all operational activities, develop strategic initiatives, manage department budget and team.',
    'open'
),
(
    'HR Business Partner',
    'HR',
    'organization',
    '[
        {"name": "Organizational Development", "level": "advanced", "years": 5},
        {"name": "Change Management", "level": "advanced", "years": 4},
        {"name": "Employee Relations", "level": "advanced", "years": 5},
        {"name": "Strategic HR", "level": "intermediate", "years": 3}
    ]'::jsonb,
    'Partner with business leaders on talent strategy, drive organizational change, develop HR programs.',
    'open'
),
(
    'Program Manager',
    'Operations',
    'organization',
    '[
        {"name": "Program Management", "level": "advanced", "years": 5},
        {"name": "Stakeholder Management", "level": "advanced", "years": 4},
        {"name": "Agile Methodologies", "level": "intermediate", "years": 3},
        {"name": "Risk Management", "level": "intermediate", "years": 3}
    ]'::jsonb,
    'Manage cross-functional programs, coordinate with stakeholders, ensure delivery of strategic initiatives.',
    'open'
);

-- Sample Research Positions
INSERT INTO gp_positions (title, department, domain, required_skills, description, status) VALUES
(
    'Principal Research Scientist',
    'R&D',
    'research',
    '[
        {"name": "Research Methodology", "level": "expert", "years": 10},
        {"name": "Statistical Analysis", "level": "expert", "years": 8},
        {"name": "Publication", "level": "expert", "years": 8},
        {"name": "Team Leadership", "level": "advanced", "years": 5}
    ]'::jsonb,
    'Lead cutting-edge research projects, publish in top-tier journals, mentor research team, secure grants.',
    'open'
),
(
    'Applied Research Engineer',
    'R&D',
    'research',
    '[
        {"name": "Machine Learning", "level": "advanced", "years": 4},
        {"name": "Research Methodology", "level": "advanced", "years": 3},
        {"name": "Python", "level": "advanced", "years": 4},
        {"name": "Experimentation", "level": "advanced", "years": 3}
    ]'::jsonb,
    'Bridge research and engineering, implement research prototypes, conduct experiments, collaborate with scientists.',
    'open'
),
(
    'Data Science Researcher',
    'R&D',
    'research',
    '[
        {"name": "Data Science", "level": "expert", "years": 5},
        {"name": "Statistical Analysis", "level": "expert", "years": 5},
        {"name": "Machine Learning", "level": "advanced", "years": 4},
        {"name": "Research Methodology", "level": "intermediate", "years": 3}
    ]'::jsonb,
    'Conduct data-driven research, develop novel algorithms, analyze complex datasets, publish findings.',
    'open'
);
