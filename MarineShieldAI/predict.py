import joblib

model = joblib.load("model/risk_model.pkl")


def predict_risk(temp, wind, humidity, pressure):

    prediction = model.predict([[temp, wind, humidity, pressure]])[0]

    if prediction == 0:
        status = "SAFE"
        score = 90
    else:
        status = "DANGER"
        score = 30

    return status, score


if __name__ == "__main__":

    status, score = predict_risk(30,8,70,1011)

    print(status)
    print(score)