import numpy as np
import kagglehub
import pandas as pd
import os

# Creating 1D, 2D, 3D Arrays
# 1D Array
array_1D = np.array([10, 20, 30, 40])

print("1D Array: \n", array_1D)

# 2D Array
array_2D = np.array([
    [10,20,30],
    [40,50,60]
])

print("2D Array: \n", array_2D)

# 3D Array
array_3D = np.array([
    [[1,2,3],
    [4,5,6]],

    [[7,8,9],
    [10,11,12]]
])

print("3D Array: \n", array_3D)

# Verifying Shapes
print("\n Shape of 1D Array: ", array_1D.shape)

print("\n Shape of 2D Array: ", array_2D.shape)
print("\n Shape of 3D Array: ", array_3D.shape)

print("\n Dimension of 1D Array: ", array_1D.ndim, "\n")

# Broadcasting
print("BROADCASTING")
print(array_1D + 5)

# Vectorised Operation
print("\n VECTORISED OPERATION")
print(array_1D * array_1D)

# Matrix Multiplication
print("\n MATRIX MULTIPLICATION")
print(array_2D @ np.array([[1,2],[3,4],[5,6]]))


# Import Dataset from Kaggle
path = kagglehub.dataset_download("harshadapatil31/student-performance-and-study-habits-dataset")
print("Path: ", path)


#To Find the path of Dataset
print(os.listdir(path))
csv_path = os.path.join(path, "student_performance_dataset.csv")

# Reading CSV File
df = pd.read_csv(csv_path)

# To keep Only Relevant Columns
df =  df[[ "study_time_hours", "attendance_percent", "previous_grade", "final_exam_score"]]

# To Print First Five Rows 
print(df.head())

# Statistics Using numpy
# For Mean
print("\n MEAN ")
print(df["study_time_hours"].mean(numeric_only=True))

# For Standard Deviation
print("\n STANDARD DEVIATION ")
print(df.std(numeric_only=True))

# For Correlation
print("\n CORRELATION")
print(df.corr(numeric_only=True))