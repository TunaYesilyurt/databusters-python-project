#CLUSTERED  (RESPONSE T/F) - (TOTAL CUSTOMERS)-(CUSTOMER TYPE)

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Importing the data and formatting its seperatipn for python to understand
data = pd.read_csv("final.csv", sep = ';')

#Applying clean theme and setting the size of visuals
plt.figure(figsize=(10,6))
sns.set_theme(style= "whitegrid")

#Generating the clustered bar chart
response_totalCustomers_customerType_clusteredBarChart = sns.countplot(
                x = "Customer Type",
                hue = "Response",
                data = data,
                palette={False: "#e74c3c", True: "#2ecc71"}


)
#Calculating the total population for each customer type to be used in percentage normalization
totals = data.groupby('Customer Type').size()

#A loop for iterating through each bar to calculate and annotate relative percentage for each part
for p in response_totalCustomers_customerType_clusteredBarChart.patches:
    height = p.get_height()
    if height > 0:

        #Determining the category index based on the bar's horizontal coordinate
        xCoord = p.get_x() + p.get_width() / 2
        label_idx = 0 if xCoord < 0.5 else 1
        xLabel = response_totalCustomers_customerType_clusteredBarChart.get_xticklabels()[label_idx].get_text()

        #Calculate the percentage of the specific segment relative to its parent category total
        categoryTotal = totals[xLabel]
        percentage = (height / categoryTotal) * 100

        # Overlay the calculated percentage as a bold annotation above each respective bar
        response_totalCustomers_customerType_clusteredBarChart.annotate(f'%{percentage:.1f}',
                                                                        (p.get_x() + p.get_width() / 2., height),
                                                                        ha='center', va='center',
                                                                        xytext=(0 , 9),
                                                                        textcoords='offset points',
                                                                        weight = "bold"
                                                                        )

#Setting the title and label names with appropiate formatting of weight and fontsize                                                                       )
plt.title("Comparison of Campaign Response Rates by Customer Type" , weight = "bold" , fontsize = 14)
plt.ylabel("Percentage", weight = "bold")
plt.xlabel("Customer Type", weight = "bold")

# Adjusting of Y-axis limit to ensure annotations do not overlap with the title or legend
plt.ylim(0, data['Customer Type'].value_counts().max() * 1.15)
plt.legend(title = "Response " , loc = "upper left")
#Fixing the layout and extracting the plot
plt.tight_layout()
plt.show()