import pandas as pd
import seaborn as sns
import pickle
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Read the dataset
df = pd.read_csv("Iris.csv")

# Display first 5 rows
print(df.head())

# Check null values
print("\nNull Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

# Histogram
# sns.set_style("whitegrid")
# plt.figure(figsize=(6,4))
# sns.histplot(df["SepalLengthCm"], bins=10, kde=True)
# plt.title("Distribution of Sepal Length")
# plt.xlabel("Sepal Length (cm)")
# plt.ylabel("Frequency")
# plt.show()

# Features (X)
X = df[["SepalLengthCm", "SepalWidthCm", "PetalLengthCm"]]

# Target (y)
y = df["Species"]

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.4,
    random_state=42
)

# Display shapes
print("\nTraining Data:", X_train.shape)
print("Testing Data :", X_test.shape)

# Create Random Forest model
rf_model = RandomForestClassifier(
    n_estimators=5,max_depth=2,
    random_state=10
)

# Train the model
rf_model.fit(X_train, y_train)

# Predict on test data
y_pred = rf_model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("\n Random forest model Accuracy:", accuracy)

#saving the random forest model in a file

with open("random_forest.pkl","wb") as file:
    pickle.dump(rf_model,file)

# Create Logistic Regression model
lr_model = LogisticRegression(max_iter=200,solver='saga')

# Train model
lr_model.fit(X_train, y_train)

# Predict
y_pred =lr_model.predict(X_test)

# Accuracy
print(" logistic regression Accuracy:", accuracy_score(y_test, y_pred))

#saving the logistic regression  model in a file

with open("logistic_regression.pkl","wb") as file:
    pickle.dump(lr_model,file)
print("\n Enter flower measurements")
sepal_length=float(input("Enter the sepal length(cm):"))
sepal_width=float(input("Enter the sepal width(cm)"))
petal_length=float(input("Enter the petal lenght(cm)"))
user_input=[[sepal_length,sepal_width,petal_length]]

rf_prediction=rf_model.predict(user_input)
print("\n Random forest prediction : ",rf_prediction[0])
lr_prediction=lr_model.predict(user_input)
print("\n Logistic Regression prediction : ",lr_prediction[0])