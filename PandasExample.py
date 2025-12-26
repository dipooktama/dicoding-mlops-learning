import pandas as pd

data = {
    "nama": ["John", "Jane", "Bob", "Alice"],
    "usia": [25, 30, 22, 28],
    "pekerjaan": ["Engineer", "Teacher", "Designer", "Doctor"]
}

df = pd.DataFrame(data)

print(df)