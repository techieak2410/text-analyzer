from sklearn.linear_model import LogisticRegression
import pickle


# training data

X = [
    [1],
    [2],
    [3],
    [10],
    [15],
    [20]
]


y = [
    "short",
    "short",
    "short",
    "long",
    "long",
    "long"
]


model = LogisticRegression()


model.fit(X,y)


# save model

pickle.dump(
    model,
    open("model.pkl","wb")
)


print("Model saved")