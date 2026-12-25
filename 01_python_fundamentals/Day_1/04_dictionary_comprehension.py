# Problem 04 — Dictionary Comprehension

models = [
    {"name": "Linear Regression", "accuracy": 0.78, "trained": True},
    {"name": "Random Forest", "accuracy": 0.89, "trained": True},
    {"name": "XGBoost", "accuracy": 0.92, "trained": True},
    {"name": "SVM", "accuracy": 0.81, "trained": False},
    {"name": "KNN", "accuracy": 0.74, "trained": True},
    {"name": "Decision Tree", "accuracy": 0.85, "trained": False}
]

# 1. Map each model's name to its accuracy.
model_with_accuracy = {
    model["name"] : model["accuracy"]
    for model in models 
}

print("Model's name mapped to its accuracy:", model_with_accuracy)
# 2. Map only trained models' names to their accuracy.
trained_models = {
    model["name"] : model["accuracy"]
    for model in models
    if model["trained"]
}
print("Only trained models are mapped", trained_models)
# 3. Map trained models with accuracy greater than 0.80 to their accuracy expressed as a percentage.
trained_models_accuracy ={
    model["name"] : model["accuracy"] * 100
    for model in models
    if model["accuracy"]>0.8 and model["trained"]
}
print("Trained models with greater than 0.8 accuracy are:", trained_models_accuracy)
# 4. Map every model's name to "Good" if its accuracy is at least 0.85, otherwise "Needs Improvement", regardless of training status.

model_good_or_not = {
    model["name"]: "Good"
    if model["accuracy"] >=0.85  else "Need Improvements"
    for model in models    
}
print("mapping model name to good or need improvenet:", model_good_or_not)