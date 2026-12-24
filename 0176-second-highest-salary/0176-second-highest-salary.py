import pandas as pd

def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:
    tmp = pd.DataFrame()

    tmp['SecondHighestSalary'] = (
        employee['salary']
        .drop_duplicates()
        .sort_values(ascending=False)
    )

    if len(tmp) < 2:
        return pd.DataFrame({'SecondHighestSalary': [None]})

    return tmp.iloc[1:2]