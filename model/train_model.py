import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# load dataset
df = pd.read_csv("dataset/railway_data.csv")

# create route column
df["Route"] = df["Source"] + "_" + df["Destination"]

# convert categorical route to columns
df = pd.get_dummies(df, columns=["Route"])

# features and target
X = df.drop(["Passenger_Count","Train_ID","Source","Destination","Date"], axis=1)
y = df["Passenger_Count"]

# split data
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# train model
model = RandomForestRegressor(n_estimators=100)
model.fit(X_train,y_train)

# save model
with open("model/model.pkl","wb") as f:
    pickle.dump(model,f)

# save feature columns
with open("model/features.pkl","wb") as f:
    pickle.dump(X.columns,f)

print("Model trained and saved successfully")