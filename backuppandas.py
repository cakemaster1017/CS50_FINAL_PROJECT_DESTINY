import pandas as pd
#used cs50ai to learn how to import sql


#pandas code:
#first, we are reading the csv file gotten from kaggle
df= pd.read_csv("lung_cancer_dataset.csv")
#then dropping column for alcohol consumption becuase entries are missing and copd_diagnosis(for ethical purposes)
new_df= df.drop(columns=['copd_diagnosis', 'alcohol_consumption', 'patient_id', 'gender'])

#need to first of all get sql, then put all the metrics in an sql table. use for display and what not
#maybe create another table for the correlations with lung cancer
#replacing strings with floats to find correlations
new_new= new_df.replace({"Yes": 1,  "No": 0, "High": 1, "Low": 0, "Medium": 0.5})
pd.set_option('future.no_silent_downcasting', True)
#print(new_new)
#getting the correlation between each metric and lung caancer to determine weight
lung_cancer_correlation= new_new.corrwith(new_new["lung_cancer"])
#print(lung_cancer_correlation)
#Trying to get the maximum values for pack years and age to get
#the calculation for the weight(user input/max * (correlations*10)
print("Pack years, age: " + str(new_df[["pack_years", "age"]].max()))
x=1
if x <= 0.25* 7.2:
    print("Risk: Low")
if x>0.25 and x<0.75*7.2:
    print("Risk:Medium")
if x>0.75*7.2:
    print("Risk:High")