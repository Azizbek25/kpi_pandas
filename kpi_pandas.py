import pandas as pd
#KPI

# ================================
# ЗАДАЧИ ПО PANDAS (СТУДЕНТЫ)
# Файл: students.xlsx
# Столбцы:
# id, first_name, last_name, age, gender, group, q1, q2, q3, q4

# q1,q2,q3,q4 - это столбцы которые хранят оценки за четверть

# ================================

# 1. Загрузить Excel файл в DataFrame и вывести первые 10 строк
df = pd.read_excel('students.xlsx')
# print(df.head(10))


# --------------------------------
# 2. Добавить новый столбец avg_score (средний балл q1-q4)

df['avg_score'] = df[['q1', 'q2', 'q3', 'q4']].mean(axis=1)
# print(df)
df.to_excel('students_avg.xlsx', index=False)


# --------------------------------
# 3. Вывести студентов, у которых avg_score >= 4.5 (отличники)

avg_students_otl = df[df['avg_score'] >= 4.5]
# print(avg_students_otl)

# --------------------------------
# 4. Отфильтровать студентов по группе (например group == "A1")

filter_grp = df[df['group'] == 'A1']
# print(filter_grp)

# --------------------------------
# 5. Найти максимальный балл по каждой четверти (q1, q2, q3, q4)

max_scr = df[['q1', 'q2', 'q3', 'q4']].max()
# print(max_scr)
# --------------------------------
# 6. Найти самого младшего студента (min age)

min_age = df['age'].min()
name_min_age_st = df[df['age'] == min_age]
# print(name_min_age_st)

# --------------------------------
# 7. Посчитать средний avg_score по каждой группе (groupby group)

avg_score = df.groupby('group')['avg_score'].mean()
# print(avg_score)
# --------------------------------
# 8. Посчитать количество студентов по полу (gender)

count_gender = df['gender'].value_counts()
# print(count_gender)

# --------------------------------
# 9. Найти сумму всех оценок по каждой четверти (q1-q4)

sum_scr = df[['q1', 'q2', 'q3', 'q4']].sum()
# print(sum_scr)

# --------------------------------
# 10. Вывести топ-3 студентов в каждой группе по avg_score
df['avg_score'] = df[['q1', 'q2', 'q3', 'q4']].mean(axis=1)
df = df.sort_values(['group', 'avg_score'])
top_3_st = df.groupby('group').head(3)
# print(top_3_st[["group", "first_name", "last_name", "avg_score"]])

# =================================



print('hello')


def func():
    ...