def classify(row):
    if row["resource"]:
        return "External DWL"
    if row["lines"]<=3:
        return "Simple"
    return "Mapping"
