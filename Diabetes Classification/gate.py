# Existing (production) model metric
baseline_model = {
    "model_version": "v1",
    "f1_score": 0.74
}

new_model = {
    "model_version": "v2",
    "f1_score": 0.78
}

IMPROVEMENT_THRESHOLD = 0.02

baseline_f1 = baseline_model["f1_score"]
new_f1 = new_model["f1_score"]

print("Baseline F1:", baseline_f1)
print("New Model F1:", new_f1)
print("Required improvement:", IMPROVEMENT_THRESHOLD)

if new_f1 >= baseline_f1 + IMPROVEMENT_THRESHOLD:
    print("Model approved for deployment")
else:
    print("Model rejected — pipeline stopped")
