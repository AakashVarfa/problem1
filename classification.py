from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

# Sample training emails
emails = [
    "Let's meet for dinner this weekend",
    "Happy birthday! Hope you have a great day",
    "Thanks for visiting my family",
    "The team meeting is scheduled for Monday",
    "Please review the project report",
    "Your interview is scheduled for Tuesday",
    "Get 50 percent off our summer sale",
    "New offers are available in our store",
    "Use this coupon for a discount",
    "The assignment is due on Friday",
    "Your lecture notes are ready",
    "The exam timetable has been published"
]

categories = [
    "Personal", "Personal", "Personal",
    "Business", "Business", "Business",
    "Promotional", "Promotional", "Promotional",
    "Educational", "Educational", "Educational"
]

# Convert text into numerical features and train the model
model = make_pipeline(
    TfidfVectorizer(stop_words="english"),
    LogisticRegression(max_iter=1000)
)

model.fit(emails, categories)

# Classify new emails
while True:
    email = input("\nEnter an email message (or 'exit'): ").strip()

    if email.lower() == "exit":
        break

    if not email:
        print("Please enter a message.")
        continue

    category = model.predict([email])[0]
    print("Predicted category:", category)