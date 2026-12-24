import joblib
import pandas as pd

model = joblib.load("best_medi_buddy_pipeline_model.pkl")


def predict_insurance_charges(age, sex, bmi, children, smoker, region):

    if not 18 <= age <= 100:
        raise ValueError("Invalid age.")

    if not 10 <= bmi <= 80:
        raise ValueError("Invalid BMI.")

    if children < 0:
        raise ValueError("Invalid number of children.")

    if sex.lower() not in ["male", "female"]:
        raise ValueError("Invalid sex.")

    if smoker.lower() not in ["yes", "no"]:
        raise ValueError("Invalid smoking status.")

    if region.lower() not in [
        "northwest", "northeast", "southeast", "southwest"
    ]:
        raise ValueError("Invalid region.")

    customer = pd.DataFrame({
        "age": [age],
        "sex": [sex.lower()],
        "bmi": [bmi],
        "children": [children],
        "smoker": [smoker.lower()],
        "region": [region.lower()]
    })

    prediction = model.predict(customer)

    return round(float(prediction[0]), 2)


if __name__ == "__main__":

    result = predict_insurance_charges(
        age=30,
        sex="male",
        bmi=27.5,
        children=1,
        smoker="no",
        region="southeast"
    )

    print("MEDIBUDDY INSURANCE PREDICTOR")
    print("-----------------------------")
    print("Predicted Charges: ₹", result)