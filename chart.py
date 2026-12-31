import matplotlib.pyplot as plt
import pandas as pd

student = {
    "students":["mavia","maaz","uzair","chahat","saima","khaliq"],
    "marks": [90,87,45,98,100,100]
}
df = pd.DataFrame(student)
print(df)
df["pas"]= df["marks"]>=50
print(df)
passed = df[df["marks"]>= 50]
print(passed)
print(df.describe(),df.info())
# THREE TYPES OF CHARTS
#1ST LINE CHART
fif ,ax = plt.subplots()
ax.plot(df["students"],df["marks"],color="blue")
ax.set_title("STUDENT CHART")
ax.set_xlabel("STUDENTS")
ax.set_ylabel("MARKS")
ax.legend()
ax.grid(True)
plt.show()
# 2ND BAR CHART
fig , ax = plt.subplots()
ax.bar(df["students"],df["marks"],color="BROWN")
ax.set_title("BAR CHART")
ax.set_xlabel("STUDENT")
ax.set_ylabel("marks")
plt.show()
# 3RD SCATTER CHART
fig , ax = plt.subplots()
ax.scatter(df["students"],df["marks"],color="PINK")
ax.set_title("SCATTER CHART")
ax.set_xlabel("STUDENT")
ax.set_ylabel("MARKS")

plt.show()