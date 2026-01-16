import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Loading the dirty dataset and applying the needed seperation style for python to understand
data=pd.read_csv("customer_personality_dirty.csv",sep=";")

#Removing the empty columns
data=data.drop(columns=["Unnamed: 17"])
data=data.drop(columns=["Unnamed: 18"])

#Standartization of column headers for professional naming conventions and clarity
data.rename(columns={
                     "cityname":"City",
                     "PREFERRED_CHANNEL":"Channel",
                     "promotion_segment":"Promotion Segment",
                     "NUM_CHILDREN":"Number Of Children",
                     "recency_days":"Recency Days",
                     "mnt_wines":"Wine Spendings",
                     " mnt_meat":"Meat Spendings",
                     "web_visits_month":"Monthly Website Visits",
                     "avg_basket_val":"Average Basket Value"
                     },inplace=True)

#Convertion of all data column names to Title Case for visual consistency
data.columns=data.columns.str.title()

data.dropna(inplace=True) #Since there are a few observation which contains N/A, dropping them won't be a huge loss for our data.

#Standartization of categorical string data by removing white space and normalizing casing
city_wo_space=data["City"].str.strip().str.capitalize()
channel_wo_space=data["Channel"].str.strip().str.capitalize()
customer_type_wo_space=data["Customer Type"].str.strip().str.capitalize()
marital_wo_space=data["Marital Status"].str.strip().str.capitalize()
education_wo_space=data["Education"].str.strip().str.title()
promotion_seg_wo_space=data["Promotion Segment"].str.strip().str.title()
gender_wo_space=data["Gender"].str.strip().str.capitalize()

#Replacing the columns with the adjusted ones
data["Education"]=education_wo_space
data["Marital Status"]=marital_wo_space
data["Customer Type"]=customer_type_wo_space
data["Channel"]=channel_wo_space
data["City"]=city_wo_space
data["Promotion Segment"]=promotion_seg_wo_space
data["Gender"]=gender_wo_space

#Removing the dollar sign in income column to make its data type correct
data["Income"]=data["Income"].str.replace("$","")

#Ensuring all columns are in correct data types.
data=data.astype({"Year":int,"Age":int,"Income":float,"Recency Days":int,"Response":bool})

#data.sort_values("City",inplace=True)
#The sorting (including following sortings) is to see the wrong inputted values.
#Correcting the wrong values in each column
transition_city={"Estanbul":"Istanbul",
                 "Entalya":"Antalya",
                 "Azmir":"Izmir"}

data["City"]=data["City"].replace(transition_city)
data["City"]=data["City"].str.replace("@","")


#data.sort_values("Education",inplace=True)
data["Education"]=data["Education"].str.replace("_"," ",)
data["Education"]=data["Education"].str.replace("#","",)
data["Education"]=data["Education"].str.replace("@","",)
data["Education"]=data["Education"].str.replace("*","",)
transition_education={"Hogh School":"High School",
                      "Hugh School":"High School",
                      "Hegh School":"High School",
                      "Hagh School":"High School",
                      "High  School":"High School",
                      "Moster":"Master"}
data["Education"]=data["Education"].replace(transition_education)

#data.sort_values("Marital Status",inplace=True)
data["Marital Status"]=data["Marital Status"].str.replace("@","",)
data["Marital Status"]=data["Marital Status"].str.replace("*","",)


transition_marital_status={"Dovorced":"Divorced",
                           "Morried":"Married",
                           "Sungle":"Single"
}

data["Marital Status"]=data["Marital Status"].replace(transition_marital_status)

#data.sort_values("Customer Type",inplace=True)
data["Customer Type"]=data["Customer Type"].str.replace("@","",)
data["Customer Type"]=data["Customer Type"].str.replace("#","",)

transition_customer_type={"Layal":"Loyal",
                          "Leyal":"Loyal",
                          "Naw":"New"
}
data["Customer Type"]=data["Customer Type"].replace(transition_customer_type)

#data.sort_values("Channel",inplace=True)
data["Channel"]=data["Channel"].str.replace("@","",)
data["Channel"]=data["Channel"].str.replace("!","",)
data["Channel"]=data["Channel"].str.replace("#","",)

transition_channel={"Sture":"Store",
                    "Wab":"Web",
                    "Wib":"Web"
}
data["Channel"]=data["Channel"].replace(transition_channel)

#data.sort_values("Promotion Segment",inplace=True)
data["Promotion Segment"]=data["Promotion Segment"].str.replace("*","",)

transition_promotion_seg={
                            "High  Sensitivity":"High Sensitivity",
                            "Law Sensitivity":"Low Sensitivity",
                            "Lew Sensitivity":"Low Sensitivity",
                            "Medium  Sensitivity":"Medium Sensitivity",
                            "Midium Sensitivity":"Medium Sensitivity"
}
data["Promotion Segment"]=data["Promotion Segment"].replace(transition_promotion_seg)

#data.sort_values("Gender",inplace=True)
data["Gender"]=data["Gender"].str.replace("@","",)
data["Gender"]=data["Gender"].str.replace("#","",)

transition_gender={
                    "F":"Female",
                    "M":"Male"
}
data["Gender"]=data["Gender"].replace(transition_gender)

#data.sort_values("Recency Days",inplace=True)
data.sort_values("Average Basket Value",inplace=True)

#Mitigating the affect of the extreme values using the Interquartile Range(IQR) and replacing outliers with the mean to maintain central tendency
#Execution of data integrity data checks by removing duplicate entries and null values
data=data.drop_duplicates()

#Outlier handling for Income
q3_income,q1_income=data["Income"].quantile([0.75,0.25])
iqr_income=q3_income-q1_income
up_whis_income=q3_income+1.5*iqr_income
low_whis_income=q1_income-1.5*iqr_income
mean_income=data["Income"].mean()
data.loc[data["Income"] > up_whis_income, "Income"] = mean_income

#Outlier handling for Recency Days
q3_rDays,q1_rDays=data["Recency Days"].quantile([0.75,0.25])
iqr_rDays=q3_rDays-q1_rDays
up_whis_rDays=q3_rDays+1.5*iqr_rDays
low_whis_rDays=q1_rDays-1.5*iqr_rDays
mean_rDays=data["Recency Days"].mean()
data.loc[data["Recency Days"] > up_whis_rDays, "Recency Days"] = mean_rDays.round()

#Outlier handling for Wine Spendings
q3_wSpendings,q1_wSpendings=data["Wine Spendings"].quantile([0.75,0.25])
iqr_wSpendings=q3_wSpendings-q1_wSpendings
up_whis_wSpendings=q3_wSpendings+1.5*iqr_wSpendings
low_whis_wSpendings=q1_wSpendings-1.5*iqr_wSpendings
mean_wSpendings=data["Wine Spendings"].mean()
data.loc[data["Wine Spendings"] > up_whis_wSpendings, "Wine Spendings"] = mean_wSpendings

#Outlier handling for Meat Spendings
q3_mSpendings, q1_mSpendings = data["Meat Spendings"].quantile([0.75, 0.25])
iqr_mSpendings = q3_mSpendings - q1_mSpendings
up_whis_mSpendings = q3_mSpendings + 1.5 * iqr_mSpendings
low_whis_mSpendings = q1_mSpendings - 1.5 * iqr_mSpendings
mean_mSpendings = data["Meat Spendings"].mean()
data.loc[data["Meat Spendings"] > up_whis_mSpendings, "Meat Spendings"] = mean_mSpendings
data.loc[data["Meat Spendings"] < low_whis_mSpendings, "Meat Spendings"] = mean_mSpendings

#Outlier handling for Average Basket Value
q3_avgBasketValue, q1_avgBasketValue = data["Average Basket Value"].quantile([0.75, 0.25])
iqr_avgBasketValue = q3_avgBasketValue - q1_avgBasketValue
up_whis_avgBasketValue = q3_avgBasketValue + 1.5 * iqr_avgBasketValue
low_whis_avgBasketValue = q1_avgBasketValue - 1.5 * iqr_avgBasketValue
mean_avgBasketValue = data["Average Basket Value"].mean()
data.loc[data["Average Basket Value"] > up_whis_avgBasketValue, "Average Basket Value"] = mean_avgBasketValue
data.loc[data["Average Basket Value"] < low_whis_avgBasketValue, "Average Basket Value"] = mean_avgBasketValue

data.to_csv("customer_personality_cleaned.csv",sep=";",index=False)