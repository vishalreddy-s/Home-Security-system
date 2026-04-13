def evaluate_risk(event):

    score = 0
    alerts = []

    time = event.get("time", "12:00")
    hour = int(time.split(":")[0])

    occupancy = event.get("occupancy", "home")
    motion = event.get("event", "none")
    signal = event.get("signal", "active")
    voltage = event.get("voltage", 220)
    day = event.get("day", "weekday")

    pet = event.get("pet_motion", False)

    # =========================
    # 1. OCCUPANCY BEHAVIOR MODEL
    # =========================
    if occupancy == "empty" and motion != "none":
        score += 50
        alerts.append("Intrusion detected in empty house")

    if occupancy == "home" and motion == "motion":
        score += 10

    # =========================
    # 2. MOTION INTELLIGENCE MODEL
    # =========================
    if motion == "motion":

        if pet:
            score += 2  # low risk
        else:
            score += 20
            alerts.append("Human-like motion detected")

    # repeated motion simulation
    if event.get("motion_spike", 0) >= 3:
        score += 30
        alerts.append("Continuous motion anomaly detected")

    # =========================
    # 3. TIME BEHAVIOR MODEL
    # =========================
    if hour < 5:
        score += 25
        alerts.append("Night-time abnormal activity")

    if hour > 23 or hour < 6:
        if motion != "none":
            score += 20

    # =========================
    # 4. WEEKDAY / WEEKEND MODEL
    # =========================
    if day == "weekend" and occupancy == "empty" and motion != "none":
        score += 35
        alerts.append("Weekend anomaly in empty house")

    # =========================
    # 5. DEVICE INTEGRITY MODEL
    # =========================
    if signal == "lost":
        score += 40
        alerts.append("Sensor signal loss (possible tampering)")

    if signal == "lost" and motion != "none":
        score += 20
        alerts.append("Possible wire cut during activity")

    # =========================
    # 6. VOLTAGE ANOMALY MODEL
    # =========================
    if voltage < 180 or voltage > 260:
        score += 20
        alerts.append("Voltage disturbance detected")

    if (hour < 5) and (voltage < 180 or voltage > 260):
        score += 25
        alerts.append("Night-time electrical anomaly")

    # =========================
    # 7. DATASET RISK INTEGRATION 🔥
    # =========================
    dataset_risk = event.get("dataset_risk", "Normal")

    if dataset_risk == "Intrusion":
        score += 60
        alerts.append("Intrusion detected (dataset)")

    elif dataset_risk == "Anomaly":
        score += 40
        alerts.append("Anomaly detected (dataset)")

    elif dataset_risk == "Environmental":
        score += 15
        alerts.append("Environmental alert (dataset)")

    # =========================
    # FINAL DECISION ENGINE
    # =========================
    if score >= 80:
        level = "🔴 CRITICAL"
    elif score >= 40:
        level = "🟡 SUSPICIOUS"
    else:
        level = "🟢 SAFE"

    return {
        "score": score,
        "level": level,
        "alerts": alerts
    }