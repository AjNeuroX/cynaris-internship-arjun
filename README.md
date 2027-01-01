Sentiment Analysis with Hugging Face Transformers

Project Description

This project performs sentiment analysis on text using a pretrained model from Hugging Face Transformers.
It identifies whether a sentence expresses positive or negative sentiment.

Technologies Used

. Python
. Hugging Face Transformers
. PyTorch

Setup Instruction

1. Create a virtual environment: python -m venv venv
2. Activate the virtual environment: .\venv\Scripts\Activate.ps1
3. Install the Libraries: python -m pip install transformers torch datasets accelerate

Run the Application

Run the command in terminal:

python -c "from transformers import pipeline;p = pipeline('sentiment-analysis');print(p('I Love this!'))"

Result

The model predicts the sentiment as POSITIVE and displays confidence score
