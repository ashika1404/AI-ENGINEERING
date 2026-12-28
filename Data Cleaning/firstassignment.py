import pandas as pd
data_set = pd.read_csv("Datasets/students_messy.csv")

#Remove the columns not needed 
data_set=data_set.drop(columns=['study_hours_per_week','attendance_pct'])

#Capitalize the first letter of each name in the column 'name'
data_set['name'] = data_set['name'].str.title()
#print(len(data_set))

#Sorting the data based on the column 'grade' , 'student_id' and 'section'
data_set=data_set.sort_values(by=['grade','section','name'])

#Removing the rows with duplicate student_id values 
#duplicates = data_set[data_set.duplicated()]
#print(duplicates)
data_set=data_set.drop_duplicates(subset=['student_id','grade','name','section'])

#Fill NaN values with 0
data_set=data_set.fillna({"math":0,"science":0,"english":0})

#Replace N with No and Y with Yes
data_set=data_set.replace({"tutoring":{'N': 'No', 'Y': 'Yes'}})

#Converting the math colum to int type
data_set['math'] = data_set['math'].astype(int)
print(data_set.to_string())
print(len(data_set))
