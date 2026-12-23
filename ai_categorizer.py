
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

import matplotlib.pyplot as plt


# =====================================
# 1. TRAINING DATA - 240 EXAMPLES
# =====================================

food = [
    "ordered pizza", "bought burger", "ate sandwich",
    "restaurant dinner", "bought groceries",
    "ordered food online", "coffee and snacks",
    "bought vegetables", "lunch at restaurant",
    "dinner with family", "bought fruits",
    "chicken meal", "breakfast at cafe",
    "ordered noodles", "bought milk",
    "ice cream purchase", "grocery store shopping",
    "tea and biscuits", "purchased rice",
    "food delivery payment", "bought bread",
    "ordered pasta", "restaurant lunch",
    "bought cooking oil", "fruit juice",
    "bought eggs", "snacks from shop",
    "ordered biryani", "purchased cheese",
    "bought chocolates",
    "ordered dinner online",
    "had dinner at restaurant",
    "paid for pizza delivery",
    "purchased fresh vegetables",
    "bought fruits from market",
    "ordered food from restaurant",
    "paid restaurant food bill",
    "bought groceries online",
    "purchased cooking ingredients",
    "ordered lunch online"
]

transport = [
    "petrol for car", "bus ticket", "train fare",
    "taxi ride", "car servicing", "auto rickshaw",
    "metro ticket", "fuel expense", "paid for parking",
    "bike petrol", "flight ticket", "car repair",
    "cab booking", "bus pass", "road toll payment",
    "bike servicing", "train reservation", "diesel purchase",
    "paid taxi fare", "vehicle insurance",
    "local bus journey", "airport cab fare",
    "scooter fuel", "highway toll charges",
    "car tyre replacement", "railway ticket",
    "paid for auto ride", "vehicle maintenance",
    "petrol pump payment", "parking charges",
    "fuel refill for my bike",
    "paid for a taxi ride",
    "petrol filled in car",
    "booked an airport taxi",
    "paid for bus journey",
    "car fuel payment",
    "bike fuel expenses",
    "paid highway toll",
    "auto fare payment",
    "train journey ticket"
]

bills = [
    "electricity payment", "water bill", "internet bill",
    "mobile recharge", "gas bill payment", "telephone bill",
    "monthly rent", "insurance payment", "wifi recharge",
    "electricity charges", "house rent payment",
    "mobile phone bill", "credit card bill",
    "monthly subscription bill", "cable tv payment",
    "water charges", "gas cylinder payment",
    "internet recharge", "maintenance charges",
    "property tax payment", "broadband bill",
    "monthly wifi payment", "electricity bill online",
    "telephone recharge", "home internet charges",
    "monthly gas bill", "phone bill payment",
    "wifi connection payment", "water supply bill",
    "apartment maintenance bill",
    "paid internet charges",
    "paid monthly wifi bill",
    "broadband charges",
    "home wifi payment",
    "monthly electricity bill",
    "paid water supply charges",
    "mobile network recharge",
    "internet connection bill",
    "monthly gas payment",
    "telephone bill payment"
]

shopping = [
    "bought new shoes", "purchased clothes", "bought a shirt",
    "shopping for jeans", "purchased a laptop",
    "bought a mobile phone", "bought a watch",
    "online shopping", "purchased a handbag",
    "bought new furniture", "purchased headphones",
    "bought a jacket", "bought sunglasses",
    "purchased a television", "bought a school bag",
    "purchased a keyboard", "bought a dress",
    "purchased a computer", "bought a table",
    "online clothes purchase", "bought a wallet",
    "purchased a bedsheet", "bought a backpack",
    "purchased a refrigerator", "bought a pair of jeans",
    "purchased a camera", "bought a water bottle",
    "purchased a sofa", "bought a wristwatch",
    "purchased a keyboard and mouse",
    "bought new clothes",
    "purchased a new laptop",
    "bought shoes online",
    "purchased a mobile",
    "bought a new backpack",
    "purchased household items",
    "bought a new jacket",
    "online electronics purchase",
    "purchased a new watch",
    "bought furniture online"
]

entertainment = [
    "movie with friends", "watched a movie",
    "cinema ticket", "concert ticket", "amusement park",
    "video game purchase", "music subscription",
    "went to a comedy show", "movie theatre booking",
    "gaming subscription", "paid for a music concert",
    "bowling with friends", "theme park ticket",
    "streaming service", "video game subscription",
    "karaoke night", "museum entry ticket",
    "attended a live show", "arcade game payment",
    "sports event ticket", "watched a theatre show",
    "online gaming payment", "paid for a music event",
    "comedy club entry", "dance performance ticket",
    "cinema hall booking", "concert hall entry",
    "amusement ride ticket", "movie streaming payment",
    "game arcade visit",
    "watched a movie yesterday",
    "went to cinema with friends",
    "paid for movie ticket",
    "online gaming charges",
    "watched a comedy show",
    "paid for streaming subscription",
    "music streaming payment",
    "concert with friends",
    "paid for amusement park",
    "video game payment"
]

other = [
    "doctor appointment", "medical expenses",
    "bought medicines", "school fees", "book purchase",
    "donation payment", "gym membership", "salon service",
    "hospital charges", "tuition fees", "paid for haircut",
    "charity contribution", "medical checkup",
    "purchased notebooks", "dentist appointment",
    "paid for coaching", "gift for friend",
    "pet care expenses", "eye checkup",
    "stationery purchase", "paid for laundry",
    "birthday gift", "pet vaccination",
    "school admission fee", "paid for dry cleaning",
    "house cleaning service", "donated to charity",
    "paid for legal service", "purchased office supplies",
    "childcare service",
    "paid doctor consultation",
    "purchased school books",
    "paid school tuition",
    "haircut charges",
    "paid laundry charges",
    "donated money to charity",
    "paid gym fees",
    "pet medical expenses",
    "paid for household cleaning"
]


# =====================================
# 2. COMBINE DATA AND LABELS
# =====================================

descriptions = (
    food + transport + bills +
    shopping + entertainment + other
)

categories = (
    ["Food"] * len(food) +
    ["Transport"] * len(transport) +
    ["Bills"] * len(bills) +
    ["Shopping"] * len(shopping) +
    ["Entertainment"] * len(entertainment) +
    ["Other"] * len(other)
)

print("TOTAL TRAINING EXAMPLES:", len(descriptions))


# =====================================
# 3. CREATE AI MODEL
# =====================================

def create_model():

    return Pipeline([
        ("tfidf", TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True
        )),

        ("classifier", LogisticRegression(
            C=2.0,
            max_iter=2000
        ))
    ])


# =====================================
# 4. EVALUATE MODEL
# =====================================

def evaluate_model():

    X_train, X_test, y_train, y_test = train_test_split(
        descriptions,
        categories,
        test_size=0.25,
        random_state=42,
        stratify=categories
    )

    test_model = create_model()

    test_model.fit(X_train, y_train)

    predictions = test_model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nMODEL EVALUATION")
    print("----------------------")

    print("Total Examples:", len(descriptions))
    print("Training Examples:", len(X_train))
    print("Testing Examples:", len(X_test))

    print("Accuracy:", round(accuracy * 100, 2), "%")

    print("\nCLASSIFICATION REPORT")

    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    # CONFUSION MATRIX

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=test_model.classes_
    )

    print("\nCONFUSION MATRIX")
    print(cm)

    display = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=test_model.classes_
    )

    display.plot(xticks_rotation=45)

    plt.title("AI Expense Model Confusion Matrix")
    plt.tight_layout()
    plt.show()


# =====================================
# 5. TRAIN FINAL MODEL
# =====================================

model = create_model()

model.fit(descriptions, categories)


# =====================================
# 6. BASIC PREDICTION
# =====================================

def predict_category(expense):

    return model.predict([expense])[0]


# =====================================
# 7. PREDICTION WITH CONFIDENCE
# =====================================

def predict_category_details(expense):

    probabilities = model.predict_proba([expense])[0]

    best_index = probabilities.argmax()

    category = str(model.classes_[best_index])

    confidence = float(probabilities[best_index] * 100)

    if confidence < 50:
        status = "Low confidence"
    else:
        status = "Good confidence"

    return category, round(confidence, 2), status


# =====================================
# 8. SMART PREDICTION
# =====================================

def smart_predict(expense):

    if not isinstance(expense, str) or not expense.strip():
        return "Please enter a valid expense"

    expense = expense.strip()

    probabilities = model.predict_proba([expense])[0]

    best_index = probabilities.argmax()

    category = str(model.classes_[best_index])

    confidence = float(probabilities[best_index] * 100)

    if confidence < 50:

        status = "Uncertain - Manual selection required"

    else:

        status = "Good prediction"

    return {
        "Expense": expense,
        "Predicted Category": category,
        "Confidence": round(confidence, 2),
        "Status": status
    }


# =====================================
# 9. MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    test_expenses = [
        "ordered pizza",
        "petrol for car",
        "electricity payment",
        "bought new shoes",
        "movie with friends",
        "paid for wifi",
        "booked a taxi",
        "bought a laptop",
        "watched a comedy show",
        "doctor appointment",
        "broadband bill",
        "airport cab fare",
        "gaming subscription",
        "bought a backpack",
        "paid for laundry"
    ]

    print("\nAI EXPENSE PREDICTIONS")
    print("----------------------")

    for expense in test_expenses:

        category = predict_category(expense)

        print("Expense:", expense)
        print("Predicted Category:", category)
        print("----------------------")

    # MODEL EVALUATION

    evaluate_model()

    # CONFIDENCE TESTING

    print("\nPREDICTION WITH CONFIDENCE")
    print("----------------------")

    confidence_expenses = [
        "ordered pizza",
        "petrol for car",
        "paid for wifi",
        "movie with friends",
        "bought new shoes"
    ]

    for expense in confidence_expenses:

        category, confidence, status = predict_category_details(expense)

        print("Expense:", expense)
        print("Category:", category)
        print("Confidence:", confidence, "%")
        print("Status:", status)
        print("----------------------")

    # SMART AI TESTING

    print("\nSMART AI PREDICTIONS")
    print("----------------------")

    extra_tests = [
        "paid internet charges",
        "fuel refill for my bike",
        "ordered dinner online",
        "bought new clothes",
        "paid electricity charges",
        "watched a movie yesterday",
        "paid monthly wifi bill",
        "purchased groceries online"
    ]

    for expense in extra_tests:

        result = smart_predict(expense)

        print(result)
        print("----------------------")
