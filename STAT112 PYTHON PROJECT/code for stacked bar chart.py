#STACKED BAR CHART (MARITAL STATUS) - (EDUCATION)


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Importing the csv data and formatting its seperation style for python to understand
data = pd.read_csv("customer_personality_clean_final_2.csv" , sep=";")

#Copying the dataset and  creating the new variable by grouping
dataForStacked = data.copy()
dataForStacked['Education'] = dataForStacked['Education'].replace(['Basic', 'High School'], 'Pre-College')

#Setting up the hierarchical order for the x-ticks
edu_order = ["Pre-College", "Bachelor", "Master", "Phd"]
dataForStacked['Education'] = pd.Categorical(dataForStacked['Education'], categories=edu_order, ordered=True)

#Defining the dimensions and setting the size
plt.figure(figsize=(12, 6))
legend_order = ["Single","Together", "Married", "Divorced", "Widow"]

#Generating the stacked bar chart
maritalStatus_education_sBarChart = sns.histplot(
    x='Education',
    hue='Marital Status',
    data=dataForStacked,
    multiple='fill', #Parameter to ylabel sums to 1 for proportional display
    shrink=0.8,      #Visually optimizing for better clarity
    palette='viridis',
    edgecolor='black',
    hue_order=legend_order
)
#Setting the title and labels with appropiate size and styles
plt.title('Marital Status Ratios According to Education Levels', weight='bold', fontsize=14)
plt.xlabel('Education Level', weight='bold')
plt.ylabel('Ratio' , weight = "bold")

#Positioning the legend box outside of chart
sns.move_legend(plt.gca(), "upper left", bbox_to_anchor=(1, 1), title='Marital Status')

#Optimizing the layout and printing the plot
plt.tight_layout()
plt.show()