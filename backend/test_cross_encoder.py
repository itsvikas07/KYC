import time

print("Importing CrossEncoder...", flush=True)

from sentence_transformers import CrossEncoder
from torch import nn

print("Loading model...", flush=True)

start = time.perf_counter()

model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2",
    max_length=256,
    device="cpu"
)

print("Model loaded in:",
      time.perf_counter() - start,
      "seconds", flush=True)

pairs = [
    [
        "What is TCP?",
        "TCP is a transport layer protocol."
    ],
    [
        "What is TCP?",
        "The library contains many books."
    ]
]

print("Prediction started...", flush=True)

start = time.perf_counter()

scores = model.predict(
    pairs,
    batch_size=2,
    activation_fn=nn.Identity(),
    show_progress_bar=True
)

print("Scores:", scores)

print("Prediction time:",
      time.perf_counter() - start,
      "seconds")