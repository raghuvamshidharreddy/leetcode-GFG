import pandas as pd

def combine_two_tables(person: pd.DataFrame, address: pd.DataFrame) -> pd.DataFrame:
    ans=person.merge(address,how='left',on=['personId','personId'])
    ans=ans[['firstName','lastName','city','state']]
    return ans