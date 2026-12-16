import pandas as pd

def find_employees(employee: pd.DataFrame) -> pd.DataFrame:
    t = employee.merge(
        employee,
        left_on='managerId',
        right_on='id',
        how='inner',
        suffixes=('_left', '_right')
    )
    t=t[t['salary_left']>t['salary_right']]
    t=pd.DataFrame(t['name_left'])
    t=t.rename(columns={'name_left':'Employee'})
    return t
