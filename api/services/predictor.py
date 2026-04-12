def predict_water(data):
    score = 0

    # pH
    if 6.5 <= data.ph <= 8.5:
        score += 1

    # Hardness
    if data.Hardness < 300:
        score += 1

    # Solids
    if data.Solids < 20000:
        score += 1

    # Chloramines
    if data.Chloramines < 10:
        score += 1

    # Sulfate
    if data.Sulfate < 400:
        score += 1

    # Conductivity
    if data.Conductivity < 600:
        score += 1

    # Organic Carbon
    if data.Organic_carbon < 15:
        score += 1

    # Trihalomethanes
    if data.Trihalomethanes < 100:
        score += 1

    # Turbidity
    if data.Turbidity < 5:
        score += 1

    # decision
    if score >= 6:
        return "Water is Safe"
    else:
        return "Water is Not Safe"