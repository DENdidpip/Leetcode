import pandas as pd

def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:
    tmp = employee.merge(
    department,
    how='inner',
    left_on='departmentId',
    right_on='id'
    )[['name_y', 'name_x', 'salary']].rename(columns={
        'name_y': 'Department',
        'name_x': 'Employee',
        'salary': 'Salary'
    }).sort_values('Salary', ascending=False)
    return tmp[tmp['Salary'] == tmp.groupby('Department')['Salary'].transform('max')]
