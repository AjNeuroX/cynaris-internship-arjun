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


Project Folder Structure

cynaris-internship-arjun/
|------venv/
|------README.md
|------reuirements.txt
|------Sentiment_Test.py

Folder and File Description
. venv/ - Contains isolated Python virtual environment and installed packages.
. README.md - Contains project information, setup instruction and decumentation.
. reuirements.txt - Lists the python libraries required for the project.
. Sentiment_Test.py - Contains the sentiment code

Main Entry Point
Sentiment_Test.py is the current entry point used to run sentiment-analysis

Configuration
No separate configuration file is currently present


Numpy Practise
1. Numpy Creation:
. Creation of 1D, 2D, 3D array using np.array()
. Verified array dimensions using .ndim
. Checked array shape using .shape

2. Broadcasting:
. Performed operations between NumPy array and scalar
. Used broadcasting to add a scalar value to every array element

3. Vectorised Operation;
. Performed element wise multiplication
. Used broadcasting to add a scalar value to every array element

4. Matrix Multiplication:
. Performed matrix multiplication using @operator

5. Kaggle Dataset Import
. Used kagglehub to download datasets
. Used os module to locate the csv file

6. Pandas
. Loaded CSV datadet using pd.read_csv
. Selected relevant columns:
  . Study time hours
  . Attendance percentage
  . Previous grade
  . Final exam score

7. Statistics Analysis:
. Performed Mean operation using mean() method
. Performed Standard Deviation using std() method
. performed Correlation using corr() method

