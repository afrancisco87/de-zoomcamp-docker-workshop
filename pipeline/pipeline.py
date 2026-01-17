import sys
import pandas as pd
print('arguments', sys.argv)
df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})

df.to_parquet('output.parquet')
month = int(sys.argv[1])
print('hello pipeline')
print(month)