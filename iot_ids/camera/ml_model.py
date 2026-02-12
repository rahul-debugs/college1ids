import os
import numpy as np
import pandas as pd
from django.conf import settings
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler


def train_model():

    dataset_path = os.path.join(settings.BASE_DIR, 'iot_ids', 'dataset.csv')

    df = pd.read_csv(dataset_path, nrows=50000)

    # Replace infinite values
    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Fill NaN values
    df.fillna(0, inplace=True)

    # Keep only numeric columns except label
    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]

    # Convert labels to numeric
    le = LabelEncoder()
    y = le.fit_transform(y)

    # Convert features to float safely
    X = X.apply(pd.to_numeric, errors='coerce')
    X.fillna(0, inplace=True)

    # Scale features (important fix)
    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, average='weighted')
    recall = recall_score(y_test, predictions, average='weighted')
    f1 = f1_score(y_test, predictions, average='weighted')

    return accuracy, precision, recall, f1
