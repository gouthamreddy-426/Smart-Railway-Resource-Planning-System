import pandas as pd

def generate_recommendations(df):

    recommendations = []

    for _,row in df.iterrows():

        capacity = row["Coaches"] * 72

        if row["Passenger_Count"] > capacity:

            extra = int((row["Passenger_Count"] - capacity)/72) + 1

            recommendations.append({
                "Train_ID":row["Train_ID"],
                "Issue":"Overcrowded",
                "Recommendation":f"Add {extra} coaches"
            })

        if row["Delay"] > 20:

            recommendations.append({
                "Train_ID":row["Train_ID"],
                "Issue":"Frequent Delay",
                "Recommendation":"Adjust schedule"
            })

    return pd.DataFrame(recommendations)