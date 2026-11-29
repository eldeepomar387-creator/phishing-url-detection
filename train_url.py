import numpy as np
import joblib
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from url_features import FEATURES

with open("phishing.csv") as f:
    header = f.readline().strip().split(",")
data = np.genfromtxt("phishing.csv", delimiter=",", skip_header=1)
X = data[:, [header.index(c) for c in FEATURES]]
y = (data[:, header.index("Result")] == -1).astype(int)  # 1 = phishing

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

models = {
    "Random Forest": RandomForestClassifier(random_state=42),
    "Logistic Regression": LogisticRegression(max_iter=500),
    "KNN": KNeighborsClassifier(n_neighbors=5),
}

best_name, best_score = None, -1
print(f"{'Model':22}{'Test acc':>10}{'CV mean':>10}")
for name, model in models.items():
    model.fit(X_train, y_train)
    test_acc = accuracy_score(y_test, model.predict(X_test))
    cv = cross_val_score(model, X, y, cv=5).mean()
    print(f"{name:22}{test_acc:>10.3f}{cv:>10.3f}")
    if cv > best_score:
        best_name, best_score = name, cv

print("\nBest model:", best_name)
best = models[best_name]
best.fit(X, y)
joblib.dump(best, "model_url.pkl")
print("Saved model_url.pkl")
