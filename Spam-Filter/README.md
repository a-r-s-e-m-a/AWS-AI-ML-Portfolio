# Spam Filter Using Machine Learning

## Project Overview

This project implements an SMS spam detection system using Python and Machine Learning. It classifies SMS messages as either spam or normal messages (ham).

The model uses **TF-IDF** to convert text messages into numerical features and **Multinomial Naive Bayes** to classify them.

## Dataset

The project uses the [SMS Spam Collection Dataset](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) from the UCI Machine Learning Repository.

The downloaded dataset used in this project contains 5,572 messages:
- 4,825 normal messages (ham).
- 747 spam messages.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Google Colab

## Project Features

- Load and process SMS messages.
- Convert message labels into numerical values.
- Split the dataset into training and testing sets.
- Convert text into numerical features using TF-IDF.
- Train a Multinomial Naive Bayes classifier.
- Evaluate the model using accuracy, precision, and recall.
- Test the model using five challenging SMS messages.

## Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 96.05% |
| Precision | 100% |
| Recall | 70.47% |

## Experiment: Testing Tricky Messages

| Message | Model Prediction | Expected Result |
|---|---|---|
| Cl@im your fr33 g1ft card now! | NOT SPAM | SPAM |
| Congratulations!!! You won a free prize. Click here! | SPAM | SPAM |
| Not free, just confirming our lunch meeting at 1pm. | NOT SPAM | NOT SPAM |
| Dear customer, kindly verify your account to receive your reward. | SPAM | SPAM |
| Hello, your meeting is confirmed. No payment or prize is required. | NOT SPAM | NOT SPAM |

The model correctly classified 4 out of the 5 test messages. It failed to detect the first spam message because of its unusual spelling.

## How to Run

1. Install the required libraries:

   `pip install -r requirements.txt`

2. Run the Python program:

   `py main.py`

3. The program downloads the dataset, trains the model, displays its performance, and tests five messages.

## What I Learned

I learned how to build a spam detection model using TF-IDF and the Multinomial Naive Bayes algorithm.

I also learned that high accuracy does not always mean a model detects every spam message. Unusual spelling and hidden characters can make spam detection more difficult.

## Project Files

- `main.py` – Python source code.
- `Spam_Filter.ipynb` – Google Colab notebook containing the code and results.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation.
