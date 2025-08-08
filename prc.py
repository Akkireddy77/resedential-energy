import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv(r"C:\Users\DMaha\OneDrive\Documents\residential_energy\residential_energy_usage (1).csv",parse_dates=["Date"])
df["Days"]=df["Date"].dt.day_name()
plt.figure(figsize=(14,5))
plt.bar(df["Days"],df["Appliance_Usage_kWh"])
plt.show()

new_date=pd.to_datetime("2025-08-01")
new_usage=15.9
new_row=pd.DataFrame({"Date":[new_date],"Application_Usage_kWh":[new_usage]})

df_upd=pd.concat([df,new_row],ignore_index=True)
df_upd.to_csv("residential_energy_usage (1).csv",index=False)


print(df.head(9))

df["7Days_Avg"]=df["Appliance_Usage_kWh"].rolling(window=7).mean()
df["dates"]=df["Date"].dt.dayofyear
x=df[["dates"]]
y=df["Appliance_Usage_kWh"]

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)

ml=LinearRegression()
ml.fit(x_train,y_train)

dates=pd.DataFrame({"dates":list(range(214,221))})
prd=ml.predict(datess)
print(prd)

prd=ml.predict(x_test)
plt.figure(figsize=(14,5))
plt.scatter(x_test,y_test,label="Actual")
plt.scatter(x_test,prd,label="predicted")
plt.legend()
print(prd)

print(df[df["Appliance_Usage_kWh"]>19.0])
plt.figure(figsize=(14,5))
plt.plot(df["Date"], df["Appliance_Usage_kWh"],label="Daily usage",color="blue")
plt.plot(df["Date"],df["7Days_Avg"],label="Weekly Avg",color="yellow")
plt.title("Energy Consumption Trend")
plt.xlabel("Date")
plt.ylabel("Energy Usage")
plt.grid(True)
plt.legend()
plt.show()

print(df)


