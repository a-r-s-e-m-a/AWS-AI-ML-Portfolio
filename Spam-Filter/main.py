
import pandas as pd
import zipfile
import urllib.request

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, precision_score, recall_score


# 1. Download and extract the dataset
url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"

urllib.request.urlretrieve(url, "sms-spam-collection.zip")

with zipfile.ZipFile("sms-spam-collection.zip", "r") as zip_ref:
    zip_ref.extractall(".")


# 2. Load the dataset
data = pd.read_csv(
    "SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"]
)

print("Dataset loaded successfully!")
print("Total messages:", len(data))


# 3. Convert labels into numbers
data["label"] = data["label"].map({
    "ham": 0,
    "spam": 1
})


# 4. Split the dataset
X = data["message"]
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 5. Convert text into numerical features
vec = TfidfVectorizer()

X_train_tfidf = vec.fit_transform(X_train)
X_test_tfidf = vec.transform(X_test)


# 6. Train the model
model = MultinomialNB()

model.fit(X_train_tfidf, y_train)

print("Spam detection model trained successfully!")


# 7. Evaluate the model
y_pred = model.predict(X_test_tfidf)

print("\nModel Performance")
print("Accuracy:", accuracy_score(y_test, y_pred) * 100, "%")
print("Precision:", precision_score(y_test, y_pred) * 100, "%")
print("Recall:", recall_score(y_test, y_pred) * 100, "%")


# 8. Test five messages
tests = [
    "Cl@im your fr33 g1ft card now!",
    "Congratulations!!! You won a free prize. Click here!",
    "Not free, just confirming our lunch meeting at 1pm.",
    "Dear customer, kindly verify your account to receive your reward.",
    "Hello, your meeting is confirmed. No payment or prize is required."
]

test_tfidf = vec.transform(tests)
predictions = model.predict(test_tfidf)

print("\nSpam Detection Experiment")

for message, prediction in zip(tests, predictions):

    result = "SPAM" if prediction == 1 else "NOT SPAM"

    print("\nMessage:", message)
    print("Prediction:", result)
