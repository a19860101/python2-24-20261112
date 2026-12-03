import pandas as pd

# 一維

data1 = pd.Series([80,92,68,74,57])

# 二維
data2 = pd.DataFrame([
    [80,92,68,74,57],
    [50,72,28,77,97]
])

data3 = pd.DataFrame([
    {
        'name': 'John',
        'age': 40,
        'score': 99
    },{
        'name': 'Mike',
        'age': 30,
        'score': 87
    }
])

data4 = pd.DataFrame({
    'name': ['John','Mike','Mary','Jane'],
    'age': [40,72,28,37],
    'score': [99,97,57,49]
})
print(data3)
print(data4)