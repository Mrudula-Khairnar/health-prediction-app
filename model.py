def predict_health(glucose, haemoglobin, cholesterol):

    risks = []

    if glucose > 140:
        risks.append("Diabetes Risk")

    if haemoglobin < 12:
        risks.append("Anaemia Risk")

    if cholesterol > 240:
        risks.append("High Cholesterol Risk")

    if len(risks) == 0:
        return "Healthy"

    return ", ".join(risks)