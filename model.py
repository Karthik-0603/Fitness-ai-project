import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# Load data
df = pd.read_csv("data.csv")

# Encode text to numbers
le_gender = LabelEncoder()
le_activity = LabelEncoder()
le_goal = LabelEncoder()

df['Gender'] = le_gender.fit_transform(df['Gender'])
df['Activity'] = le_activity.fit_transform(df['Activity'])
df['Goal'] = le_goal.fit_transform(df['Goal'])

X = df[['Age', 'Gender', 'Height', 'Weight', 'BMI', 'Activity']]
y = df['Goal']

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open("fitness_model.pkl", "wb"))

print("Model trained and saved successfully!")
