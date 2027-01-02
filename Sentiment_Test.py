from transformers import pipeline

classifier = pipeline("sentiment-analysis")
texts = [
    "I love this product",
    "This product is terrible",
    "The experience was okay"
]

results = classifier(texts)

for text, result in zip(texts, results):
    print(f"Text : {text}")
    print(f"Sentiment : {result['label']}")
    print(f"Confidence : {result['score']:.4f}")
    print("-" * 30)

