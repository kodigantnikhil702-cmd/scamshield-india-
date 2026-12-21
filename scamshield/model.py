"""Small ML model (TF-IDF + Logistic Regression) trained on data/sample_messages.csv."""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "sample_messages.csv"
MODEL_PATH = ROOT / "models" / "model.joblib"


def build_pipeline():
    features = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), lowercase=True, sublinear_tf=True)),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4), lowercase=True, sublinear_tf=True)),
    ])
    clf = LogisticRegression(C=5, max_iter=1000, class_weight="balanced")
    return Pipeline([("features", features), ("clf", clf)])


def train(data_path=DATA_PATH, out_path=MODEL_PATH, verbose=True):
    df = pd.read_csv(data_path).dropna()
    X, y = df["text"], df["label"]
    if verbose:
        cv = cross_val_score(build_pipeline(), X, y, cv=5)
        print(f"5-fold CV accuracy: {cv.mean():.2%} (+/- {cv.std():.2%})  on {len(df)} messages")
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
        print(classification_report(yte, build_pipeline().fit(Xtr, ytr).predict(Xte)))
    model = build_pipeline().fit(X, y)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, out_path)
    if verbose:
        print(f"Saved model -> {out_path}")
    return model


def load_or_train():
    if Path(MODEL_PATH).exists():
        return joblib.load(MODEL_PATH)
    return train(verbose=False)
