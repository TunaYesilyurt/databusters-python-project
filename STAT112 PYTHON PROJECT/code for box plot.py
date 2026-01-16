#BOX PLOT (CHANNEL) - (AVERAGE BASKET VALUE) 3 AYRI BOX PLOT , DISTRIBUTİON AVG

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Importing the needed data from dataset and formatting its seperation stlye for python to understand
data = pd.read_csv("customer_personality_clean_final_2.csv" , sep = ';')

#Custom palette definiton for the plot
my_palette = ["#27ae60", "#2980b9", "#e67e22"]  # Green, Blue, Orange

#Setting the size of visuals
plt.figure(figsize=(10, 6))

#Generating the box plot
avgBasketValue_chanel_boxPlot = sns.boxplot(
    x='Channel',
    y='Average Basket Value',
    data=data,
    palette=my_palette,
    showmeans=True, #It is used to include the arithmetic mean in addition to the median
    meanprops={"marker": "o", "markerfacecolor": "black", "markeredgecolor": "black", "markersize": "5.5"}
)


#Applying bold formations for labels in seaborn style
avgBasketValue_chanel_boxPlot.set_xlabel(avgBasketValue_chanel_boxPlot.get_xlabel(), fontdict={'weight': 'bold'})
avgBasketValue_chanel_boxPlot.set_ylabel(avgBasketValue_chanel_boxPlot.get_ylabel(), fontdict={'weight': 'bold'})

#Rotating the x-axis labels to prevent overlap and improve clarity
avgBasketValue_chanel_boxPlot.tick_params(axis='x', labelrotation=45)

#Implementing a dashed horizontal grid to facilitate precise value estimation along the y-axis
avgBasketValue_chanel_boxPlot.grid(axis='y', linestyle='--', alpha=0.7)

#Setting up to title and adjusting the y-axis value range to improve clarity
plt.title("The Distributions of Preferred Channels" , weight='bold' )
plt.yticks(range(0, 300, 25))
#Optimizing the layouts and extracting the plot
plt.tight_layout()
plt.show()
