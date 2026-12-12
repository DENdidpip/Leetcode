import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    salaries = employee['salary'].drop_duplicates().sort_values(ascending=False)
    res = salaries.iloc[N-1] if 0 < N <= len(salaries) else None
    return pd.DataFrame({f"getNthHighestSalary({N})": [res]})
