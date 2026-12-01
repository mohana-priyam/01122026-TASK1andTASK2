import json
from pathlib import Path

DATA_DIR = Path(__file__).parent
DATA_DIR.mkdir(exist_ok=True)

documents = [
    {
        "id": "HR001",
        "source": "attendance_policy.txt",
        "text": "Employees must arrive at work by 9:00 AM. Standard working hours are 9:00 AM to 6:00 PM, Monday to Friday. Employees must record attendance using the company attendance system. Late arrivals must be reported to the manager."
    },
    {
        "id": "HR002",
        "source": "leave_policy.txt",
        "text": "Full-time employees receive 12 casual leaves and 12 sick leaves per calendar year. Leave requests must be submitted to the manager at least two days in advance. Emergency sick leave must be reported as soon as possible. Unused casual leave cannot be carried forward."
    },
    {
        "id": "HR003",
        "source": "salary_policy.txt",
        "text": "Employee salaries are paid on the last working day of every month. Basic salary is determined by the employee's compensation agreement. Salary deductions may include provident fund and applicable tax. Payslips are available through the employee portal."
    },
    {
        "id": "HR004",
        "source": "work_from_home_policy.txt",
        "text": "Employees may request work from home with prior manager approval. Remote employees must remain available during normal working hours from 9:00 AM to 6:00 PM. Employees must attend scheduled online meetings and protect confidential company information."
    },
    {
        "id": "HR005",
        "source": "performance_policy.txt",
        "text": "Employee performance is reviewed annually. Managers evaluate employees based on productivity, quality of work, teamwork, attendance and achievement of assigned goals. Employees receive feedback during performance review meetings."
    },
    {
        "id": "HR006",
        "source": "training_policy.txt",
        "text": "New employees attend an onboarding program during their first week. Technical training is provided according to job responsibilities. Employees can request additional training through their reporting manager."
    },
    {
        "id": "HR007",
        "source": "employee_directory.txt",
        "text": "Employee 101 is Arun, Developer, IT department, monthly salary 45000. Employee 102 is Priya, HR Executive, HR department, monthly salary 40000. Employee 103 is Karthik, Accountant, Finance department, monthly salary 38000. Employee 104 is Divya, Tester, IT department, monthly salary 42000. Employee 105 is Rahul, Sales Executive, Sales department, monthly salary 35000."
    },
    {
        "id": "HR008",
        "source": "employee_directory.txt",
        "text": "Employee 106 is Meena, HR Manager, HR department, monthly salary 60000. Employee 107 is Vijay, Senior Developer, IT department, monthly salary 65000. Employee 108 is Anitha, Analyst, Finance department, monthly salary 48000. Employee 109 is Suresh, Sales Manager, Sales department, monthly salary 55000. Employee 110 is Kavya, Data Engineer, IT department, monthly salary 58000."
    },
    {
        "id": "HR009",
        "source": "benefits_policy.txt",
        "text": "Eligible full-time employees can enroll in the company health insurance plan. Employees should contact HR for policy coverage, dependent enrollment and claim assistance. Benefit details are provided during employee onboarding."
    },
    {
        "id": "HR010",
        "source": "resignation_policy.txt",
        "text": "Employees who resign must submit a written resignation to their reporting manager and HR. The standard notice period is 30 days unless the employment agreement specifies otherwise. HR coordinates the exit interview and final settlement process."
    }
]

questions = [
    ("What time should employees arrive at work?", "Employees must arrive by 9:00 AM.", "attendance_policy.txt"),
    ("What are the standard working hours?", "Standard working hours are 9:00 AM to 6:00 PM.", "attendance_policy.txt"),
    ("Which days are normal working days?", "Monday to Friday.", "attendance_policy.txt"),
    ("How should employees record attendance?", "Using the company attendance system.", "attendance_policy.txt"),
    ("Who should be informed about late arrival?", "The employee's manager.", "attendance_policy.txt"),

    ("How many casual leaves are provided annually?", "12 casual leaves.", "leave_policy.txt"),
    ("How many sick leaves are provided annually?", "12 sick leaves.", "leave_policy.txt"),
    ("How early should normal leave requests be submitted?", "At least two days in advance.", "leave_policy.txt"),
    ("Can unused casual leave be carried forward?", "No, unused casual leave cannot be carried forward.", "leave_policy.txt"),
    ("How should emergency sick leave be reported?", "As soon as possible.", "leave_policy.txt"),

    ("When are monthly salaries paid?", "On the last working day of every month.", "salary_policy.txt"),
    ("Where can employees access their payslips?", "Through the employee portal.", "salary_policy.txt"),
    ("What are possible salary deductions?", "Provident fund and applicable tax.", "salary_policy.txt"),

    ("Who approves work from home requests?", "The employee's manager.", "work_from_home_policy.txt"),
    ("What are remote working hours?", "9:00 AM to 6:00 PM.", "work_from_home_policy.txt"),
    ("Must remote employees attend online meetings?", "Yes, they must attend scheduled online meetings.", "work_from_home_policy.txt"),

    ("How often is employee performance reviewed?", "Annually.", "performance_policy.txt"),
    ("Name two performance evaluation factors.", "Productivity and quality of work.", "performance_policy.txt"),
    ("Who evaluates employee performance?", "Managers.", "performance_policy.txt"),

    ("When does new employee onboarding take place?", "During the first week.", "training_policy.txt"),
    ("How can employees request additional training?", "Through their reporting manager.", "training_policy.txt"),

    ("What is Arun's employee ID?", "101.", "employee_directory.txt"),
    ("Which department does Priya work in?", "HR.", "employee_directory.txt"),
    ("What is Divya's designation?", "Tester.", "employee_directory.txt"),
    ("What is Meena's monthly salary?", "60000.", "employee_directory.txt"),
    ("Who works as a Data Engineer?", "Kavya.", "employee_directory.txt"),

    ("What benefit can eligible full-time employees enroll in?", "The company health insurance plan.", "benefits_policy.txt"),
    ("Who should employees contact for insurance claim assistance?", "HR.", "benefits_policy.txt"),
    ("What is the standard resignation notice period?", "30 days unless the employment agreement specifies otherwise.", "resignation_policy.txt"),
    ("Who coordinates the employee exit interview?", "HR.", "resignation_policy.txt")
]

golden_dataset = []

for index, (question, answer, source) in enumerate(questions, start=1):
    golden_dataset.append({
        "question_id": f"Q{index:02d}",
        "question": question,
        "ground_truth": answer,
        "expected_source": source
    })

with open(DATA_DIR / "documents.json", "w", encoding="utf-8") as file:
    json.dump(documents, file, indent=4, ensure_ascii=False)

with open(DATA_DIR / "golden_30.jsonl", "w", encoding="utf-8") as file:
    for item in golden_dataset:
        file.write(json.dumps(item, ensure_ascii=False) + "\n")

print("DATASET CREATED SUCCESSFULLY!")
print("Documents:", len(documents))
print("Golden questions:", len(golden_dataset))
print("Output: data/documents.json")
print("Output: data/golden_30.jsonl")

