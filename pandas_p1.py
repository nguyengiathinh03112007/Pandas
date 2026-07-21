import pandas as pd

"""-------------------------------SERIES---------------------------------"""

#   Series = A Pandas 1-dimensional labeled array that can hold any data type
#           Think of it like a single colum in a excel sheet
"""
data = [100, 102, 104, 202, 209]

series = pd.Series(data, index=['a', 'b', 'c', 'd', 'e']) #The default index is (0, 1, 2)
series.loc["c"] = 200   #loc: Location by label -> Trả về giá trị tương ứng với hàng c
                        #Chuyển giá trị của hàng "c" thành 200 -> như pointer

print(series.iloc[1])   #Work as loc but instead of return the value by the name of the row,
                        #it returns by the index of the row.
print(series["a"])  #Không nên dùng dù kết quả trả về như nhau vì:
#                    -> Làm việc với dữ liệu lớn hoặc phức tạp có index của Series
#                       cũng là các số nguyên nhưng không bắt đầu từ 0 hoặc bị nhảy cóc.

print(series[series >= 200])

#   EX1 (dict)
calories = {"Day 1": 1750, "Day 2": 2100, "Day 3": 1820}

series = pd.Series(calories)
print(series)
series.loc["Day 1"] += 500
print(series.loc["Day 1"])
print(series[series < 2000])
"""
"""------------------------------DATA FRAMES-----------------------------------"""

#   DataFrame = A tabular data structure with rows AND columns. (2-dimensional)
#               Similar to an Excel spreadsheet.
"""
data = {"Name": ["Spongebob", "Patrick", "Squidward"],
        "Age": [20, 23, 42]
        }
df = pd.DataFrame(data, index=["Employee 1", "Employee 2", "Employee 3"])
print(df.loc["Employee 1"])

#   Add a new column
df["Job"] = ["Cook", "N/A", "Cashier"]

#   Add a new row(s)
new_rows = pd.DataFrame([{"Name":"Sandy", "Age": 28, "Job": "Engineer"},
                        {"Name":"Mr.Crap", "Age": 56, "Job": "Manager"}],
                       index = ["Employee 4", "Employee 5"])
df = pd.concat([df, new_rows])

print(df)
"""

"""--------------------------IMPORTING(CSV & JSON)-----------------------------"""

df = pd.read_csv("data.csv")
#   For json file:
"""df = pd.read_json("data.json")"""

#   If the data too long,
#   it will print the first and last 5 rows of the data file.
print(df)

#   To print all the rows in file, use:
"""print(df.to_string())"""


"""-------------------------------SELECTION---------------------------------"""

#   Selection by column
print(df["Name"])   # A single column
"""print(df[["Name", "Weight"]])"""   # Multiple columns

df = pd.read_csv("data.csv", index_col = "Name")
"""
#   Selection by row
print(df.loc["Pikachu"])    # A single row
print(df.loc["Pikachu", ["Height", "Weight"]])  # A single row and 2 cols
#   ->[row, col]

print(df.iloc[0:10:2, 0:3])  #print rows from index 0 to 10 with
#     [    row     ,     col    ]
#   ->[min:max:jump, min:max:jump]
"""

pokemon = input("Enter the pokemon name: ")

try:
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} is not in the dataframe")

"""-------------------------------FILTERING---------------------------------"""

#   Filtering = Keeping the rows that match the condition

tall_pokemon = df[df["Height"] >= 2]
legendary_pokemon = df[df["Legendary"] == True]
water_pokemon = df[(df["Type1"]=="Water") |
                   (df["Type2"]=="Water")]
ff_pokemon = df[(df["Type1"] == "Fire") &
                (df["Type2"] == "Flying")]

print(tall_pokemon)

"""---------------------------AGGREGATEION-----------------------------------"""

#       aggregate function = Reduced a set of values into a single summary value
#                            Used to summarize anf analyze data
#                            Often used with groupby() function

#   For the whole dataframe
print(df.mean(numeric_only=True))   #Find the average number of each col.
print(df.sum(numeric_only=True))    #The total of each col.
print(df.min(numeric_only=True))    #The minimum of each col.
print(df.max(numeric_only=True))    #The maximum of each col.
print(df.count())                   #Count the total of each col. (include everything have value)

#   Single col.
print(df["Height"].mean())   #Find the average number of the col.
print(df["Height"].sum())    #The total of the col.
print(df["Height"].min())    #The minimum of the col.
print(df["Height"].max())    #The maximum of the col.
print(df["Height"].count())  #Count the total of the col. (include everything have value)

group = df.groupby("Type1")  #Group is an object
#                               ->When you print group, it will return a series

print(group["Height"].mean())   #Average height of each group by Type1
print(group["Height"].count())  #The number of each pokemon's type

"""------------------------------DATA CLEANING------------------------------"""

#   Data cleaning = the process of fixing/removing:
#                   incomplete, incorrect, or irrelevant data.
#                   ~75%of work done with Pandas is data cleaning.

# 1. Drop irrelevant columns.
df = df.drop(columns = ["Legendary", "No"])    #Remove column legendary and no

# 2. Handle missing data
df = df.dropna(subset=["Type2"])    #Remove row without type2
df = df.fillna({"Type2": "None"})   #Replace the "Nan" at type2 col with "None"

# 3. Fixing inconsistent values
df["Type1"] = df["Type1"].replace({"Grass": "GRASS",
                                   "Fire": "FIRE",
                                   "Water": "WATER"})

# 4. Standardize text
df["Name"]= df["Name"].str.lower()

# 5. Fix data types
df["Legendary"] = df["Legendary"].astype(bool)

# 6. Remove duplicate values
df = df.drop_duplicates()