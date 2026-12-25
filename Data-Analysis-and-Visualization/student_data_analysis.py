import numpy as np
import pandas as pd
import random

name = ["dato", "ana", "tiko", "gio", "lizi", "anano", "tornike", "nika", "tako", "mari"]
subject = ["programming", "math", "science", "engineering"]

df = pd.DataFrame({
    "name": np.random.choice(name, 50),
    "age": np.random.randint(17, 30, 50),
    "gender": np.random.choice(["M", "F"], 50),
    "hours_studied": np.random.randint(1, 5, 50),
    "subject": np.random.choice(subject, 50),
    "passed": np.random.choice(["Yes", "No"], 50)
})

df.to_excel("students.xlsx")

df_read = pd.read_excel("students.xlsx")

mean_age = df["age"].mean()
print("საშუალო ასაკი:", mean_age)

gender_count = df["gender"].value_counts()
print("სქესის რაოდენობა:", gender_count)

passed_counts = df["passed"].value_counts()
passed_percent = passed_counts["Yes"] / len(df) * 100
print("ჩაბარების პროცენტი:", passed_percent, "%")

mean_hours = df["hours_studied"].mean()
print("საშუალოდ რამდენი საათი სწავლობენ სტუდენტები:", mean_hours)


name = ["dato", "ana", "tiko", "gio", "lizi", "anano", "tornike", "nika", "tako", "mari"]
subject = ["programming", "math", "science", "engineering"]

df = pd.DataFrame({
    "name": np.random.choice(name, 50),
    "age": np.random.randint(17, 30, 50),
    "gender": np.random.choice(["M", "F"], 50),
    "hours_studied": np.random.randint(1, 5, 50),
    "subject": np.random.choice(subject, 50),
    "passed": np.random.choice([True, False], 50)
})

X = df[["age", "hours_studied"]]
y = df["passed"]

print("X (შემავალი ცვლადები):")
print(X.head())
print("\ny (გამომავალი ცვლადი):")
print(y.head())

df["attendance"] = np.random.randint(50, 101, 50)

X = df[["age", "hours_studied", "attendance"]]

print("\nX ახალი სვეტით (age, hours_studied, attendance):")
print(X.head())
