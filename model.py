import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

df = pd.read_csv('customer_churnNew1.csv')

X = df[['Gender','Age','Tenure','MonthlyCharges','TotalCharges','PaymentMethod','ContractType','InternetService','StreamingServices','TechSupport']]
y = df['Churn']

regressor_model = DecisionTreeClassifier()
regressor_model.fit(X,y)

pickle.dump(regressor_model, open('regressor_model.pkl', 'wb'))