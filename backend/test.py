import pickle
with open('tfidf_vectorizer.pkl', 'rb') as f:
    obj = pickle.load(f)
print(type(obj))           # Shows the object's class
print(obj)                 # Prints a summary (may be long)
print(obj.get_params())    # For scikit-learn models/vectorizers
P