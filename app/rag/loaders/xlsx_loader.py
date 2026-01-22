import pandas as pd

def load_xlsx(path: str) -> str:
    df = pd.read_excel(path)
    return df.to_csv(index=False)