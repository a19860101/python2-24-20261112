import pandas as pd

df = pd.read_json('TransService.json')

# print(df[['animal_place','animal_Variety']])
# print(df['animal_Variety'].unique())

df['animal_Variety'] = df['animal_Variety'].astype('str').str.strip()

# print(df['animal_Variety'].unique())
df['animal_Variety'] = df['animal_Variety'].replace({
    '混種犬':'混種狗',
    '玩具貴賓犬':'迷你貴賓犬',
    '':'未確認',
    '其他':'未確認'
})
# print(df['animal_Variety'].unique())

# print(df['animal_Variety'].value_counts().head(10))
print(df['animal_Variety'].value_counts(ascending=True).head(10))

columns = {
    'animal_place': '所在地',
    'animal_Variety': '品種',
    'animal_sex':'性別',
    'animal_opendate':'開放認養時間(起)',
    'animal_closeddate':'開放認養時間(迄)',
    'shelter_tel':'連絡電話'
}
animals = df[list(columns)].rename(columns=columns)

animals.to_excel('動物認領養.xlsx')
