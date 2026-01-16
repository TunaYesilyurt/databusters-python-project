#SCATTER PLOT (AVG BASKET VALUE) - (MEAT SPENDINGS)

import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde
import numpy as np
import pandas as pd

#Importing the needed data from dataset and formatting the seperation style for python to understand
data = pd.read_csv('customer_personality_clean_final_2.csv' , sep = ';')

#Preparing of variables for density estimation
x = data["Average Basket Value"]
y = data["Meat Spendings"]
xy = np.vstack([x, y])

# Perform Gaussian Kernel Density Estimation (KDE) to calculate the point density
# This allows us to visualize where the data points are most concentrated
data['density'] = gaussian_kde(xy)(xy)

#Setting the appropiate visual sizes for plot
plt.figure(figsize=(10, 6))

#Generating the scatter plot
avgBasketValue_meatSpendings_scatterPlot = sns.scatterplot(
                x="Average Basket Value",
                y="Meat Spendings",
                hue="density",
                size="density",
                palette="Reds", #For highlighting high-density ares better than any other palette
                data=data,
                alpha=0.7, #For managing transparency
                legend=False,
                edgecolor = None
)
#Setting up the label names and labels with appropiate weights using seaborn style
avgBasketValue_meatSpendings_scatterPlot.set_xlabel(avgBasketValue_meatSpendings_scatterPlot.get_xlabel(), fontdict={'weight': 'bold'})
avgBasketValue_meatSpendings_scatterPlot.set_ylabel(avgBasketValue_meatSpendings_scatterPlot.get_ylabel(), fontdict={'weight': 'bold'})

#Setting the title and weight
plt.title("The Relation between Average Basket Values and Meat Spendings" , weight = "bold")

#Fixing the layouts and extracting the plot
plt.tight_layout()
plt.show()