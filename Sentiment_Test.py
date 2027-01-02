from transformers import pipeline

p = pipeline("sentiment-analysis")

print(p("I Love this!"))

