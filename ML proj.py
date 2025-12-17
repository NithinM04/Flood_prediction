import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt

# Load your dataset
df = pd.read_csv(r'C:\Users\91821\OneDrive\Desktop\machine learning proj\flood.csv')

# Create target label based on environmental logic
df['FloodRisk'] = ((df['Deforestation'] > 7) | (df['ClimateChange'] > 7)) & (df['RiverManagement'] < 5)
df['FloodRisk'] = df['FloodRisk'].astype(int)

# Check class distribution
print(df['FloodRisk'].value_counts())


# Drop any irrelevant columns (if any)
X = df.drop(columns=['FloodRisk'])
y = df['FloodRisk']

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the logistic regression model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
print("\n--- Evaluation ---")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# Confusion Matrix Visualization
sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()
