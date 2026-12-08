import pandas as pd
import numpy as np
import os

os.makedirs('./GitHub/data', exist_ok=True)

df1=pd.read_csv('./work/StormEvents.csv', low_memory=False)
df2=pd.read_csv('./work/StormEvents_fe_embedding_fin.csv',low_memory=False)

def split_df(df, n):
    # Split the DataFrame in blocks of consecutive rows
    bounds = np.array_split(np.arange(len(df)), n)
    return [df.iloc[idx[0]:idx[-1] + 1] for idx in bounds if len(idx)]

chunks1=split_df(df1, 5)
for i, chunk in enumerate(chunks1):
    chunk.to_parquet(f'./GitHub/data/StormEvents_part_{i+1}.parquet', engine='pyarrow', compression='zstd')

chunks2=split_df(df2, 15)
for i, chunk in enumerate(chunks2):
    chunk.to_parquet(f'./GitHub/data/StormEvents_fe_embedding_fin_part_{i+1}.parquet', engine='pyarrow', compression='zstd')