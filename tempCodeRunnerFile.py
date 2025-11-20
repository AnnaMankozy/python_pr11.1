import pandas as pd

df = pd.DataFrame({
    "Name": [
        "Ivanenko_Petro",
        "Sydorenko_Ivan",
        "Kovalenko_Olena",
        "Melnyk_Anna",
        "Petrenko_Mykola",
        "Bondar_Maria",
        "Hrytsenko_Vasyl",
        "Shevchenko_Yulia",
        "Demchenko_Oleh",
        "Romanyuk_Iryna"
    ],

    "Height_cm": [180, 175, 165, 170, 190, 160, 178, 168, 185, 167],

    "Gender": ["m", "m", "f", "f", "m", "f", "m", "f", "m", "f"]
})

df["Weight_kg"] = [80, 76, 60, 65, 90, 55, 78, 62, 85, 59]

print("DataFrame:\n", df)
print("\nПерші 3 рядки:\n", df.head(3))
print("\nТипи даних:\n", df.dtypes)
print("\nРозмір DataFrame (рядки, стовпці):\n", df.shape)
print("\nОписова статистика:\n", df.describe())

filtered_df = df[df["Weight_kg"] > 75]
print("\nЛюди з вагою > 75 кг:\n", filtered_df)

sorted_by_weight = df.sort_values(by="Weight_kg", ascending=False)
print("\nСортування за спаданням ваги:\n", sorted_by_weight)

grouped_height = df.groupby("Gender")["Height_cm"].mean()
print("\nСередня висота за статтю:\n", grouped_height)

avg_weight_gender = df.groupby("Gender")["Weight_kg"].mean()
print("\nСередня вага за статтю:\n", avg_weight_gender)

max_weight = df.groupby("Gender")["Weight_kg"].max()
print("\nМаксимальна вага за статтю:\n", max_weight)

gender_counts = df["Gender"].value_counts()
print("\nКількість людей за статтю:\n", gender_counts)