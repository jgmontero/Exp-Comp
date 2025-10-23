import numpy as np
import time
import random
import csv
from typing import List, Tuple, Union

# Define constants for clarity
ARRAY_BATCH_SIZE = 10
RUNS_PER_SIZE = 10

def FixedSizeRandomValuesCuadraticMatrixGenerator(n: int) -> np.ndarray:
    """
    Generates an n x n NumPy array filled with random integers.
    The range is [-50,000,000, 50,000,000].
    """
    # np.random.randint(low, high, size) generates [low, high)
    # 100000000 ensures the range is 100 million wide.
    low = -50000000
    high = 50000000
    # Add 1 to high to ensure 50,000,000 is inclusive in the random range
    matrix = np.random.randint(low, high + 1, size=(n, n), dtype=np.int32)
    return matrix

def PrintCuadraticMatrix(matrix: np.ndarray):
    """Prints the matrix (using NumPy's built-in print for brevity)"""
    print("Matrix:")
    print(matrix)

def CuadraticMaxtrixMultiplication(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """
    Performs C = A * B matrix multiplication using NumPy's dot product operator (@).
    This is significantly faster than manual nested loops.
    """
    return A @ B

def MatrixArrayBatchGenerator(n: int, matrix_size: int) -> List[np.ndarray]:
    """
    Generates a list of 'n' quadratic matrices of 'matrix_size'.
    Python uses lists of arrays instead of a 3D C++ array (int***).
    """
    array = [FixedSizeRandomValuesCuadraticMatrixGenerator(matrix_size) for _ in range(n)]
    return array

def MatrixRandomSelectionMultiplicationTime(matrix_array: List[np.ndarray]) -> float:
    """
    Multiplies two randomly selected matrices and returns the execution time in seconds.
    """
    # Select two random indices from the array
    idx1 = random.randrange(ARRAY_BATCH_SIZE)
    idx2 = random.randrange(ARRAY_BATCH_SIZE)

    start = time.perf_counter() # High resolution timing
    
    # Multiplication is handled by NumPy
    CuadraticMaxtrixMultiplication(matrix_array[idx1], matrix_array[idx2])

    end = time.perf_counter()
    return end - start

def MatrixRandomSelectionMultiplicationTimeSetRuns(matrix_array: List[np.ndarray]) -> List[float]:
    """
    Runs the multiplication timing 'RUNS_PER_SIZE' times.
    """
    timeset = []
    for _ in range(RUNS_PER_SIZE):
        timeset.append(MatrixRandomSelectionMultiplicationTime(matrix_array))
    return timeset

def joinTimeSets(set1: List[float], set2: List[float], set3: List[float]) -> List[float]:
    """Joins three time sets."""
    return set1 + set2 + set3

def ResultSetToCSV(timeset: List[float], filename: str):
    """Writes the time set results to a CSV file."""
    
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file, delimiter=',', quotechar=' ', quoting=csv.QUOTE_MINIMAL)
        writer.writerow(["Run", "Time", "Size"])
        
        for i, time_val in enumerate(timeset):
            # Determine the size based on the index (as in the C++ logic)
            run_number = i + 1
            if i < RUNS_PER_SIZE:
                size = 500
            elif i < RUNS_PER_SIZE * 2:
                size = 1000
            else:
                size = 2000
            
            # Write run number, time, and size
            writer.writerow([run_number, time_val, size])
            
    print(f"Results saved to {filename}")

def PrintTimeSet(timeset: List[float]):
    """Prints a time set."""
    print("\n")
    print("Time set:")
    print(" ".join(f"{t:.6f}" for t in timeset))
    print("\n")

def main():
    print("NxN Python Program Initialized (Using NumPy).")
    
    # --- 500x500 Matrices ---
    size500 = 500
    print(f" {size500}x{size500} matrix set generation started")

    start_time = time.perf_counter()
    matrix500_array = MatrixArrayBatchGenerator(ARRAY_BATCH_SIZE, size500)
    duration = time.perf_counter() - start_time

    print(f" {size500}x{size500} matrix set generation took {duration:.6f} seconds.")
    print(f" {size500}x{size500} matrix generation completed.")

    print(f"Starting random selection and multiplication of {RUNS_PER_SIZE} runs for {size500}x{size500} matrices.")
    timeset500 = MatrixRandomSelectionMultiplicationTimeSetRuns(matrix500_array)
    
    # Note: Python's automatic garbage collection handles memory cleanup.
    # Setting the reference to None is not strictly necessary but harmless.
    matrix500_array = None

    # --- 1000x1000 Matrices ---
    size1000 = 1000
    print(f" {size1000}x{size1000} matrix generation started")

    start_time = time.perf_counter()
    matrix1000_array = MatrixArrayBatchGenerator(ARRAY_BATCH_SIZE, size1000)
    duration = time.perf_counter() - start_time

    print(f"Matrix set generation took {duration:.6f} seconds.")
    print("Matrix generation completed.")

    print(f"Starting random selection and multiplication of {RUNS_PER_SIZE} runs for {size1000}x{size1000} matrices.")
    timeset1000 = MatrixRandomSelectionMultiplicationTimeSetRuns(matrix1000_array)
    matrix1000_array = None

    # --- 2000x2000 Matrices ---
    size2000 = 2000
    print(f" {size2000}x{size2000} matrix generation started")

    start_time = time.perf_counter()
    matrix2000_array = MatrixArrayBatchGenerator(ARRAY_BATCH_SIZE, size2000)
    duration = time.perf_counter() - start_time

    print(f"Matrix set generation took {duration:.6f} seconds.")
    print("Matrix generation completed.")

    print(f"Starting random selection and multiplication of {RUNS_PER_SIZE} runs for {size2000}x{size2000} matrices.")
    timeset2000 = MatrixRandomSelectionMultiplicationTimeSetRuns(matrix2000_array)
    matrix2000_array = None

    # --- Final Results ---
    print(f"{size500}x{size500} multiplication times ({RUNS_PER_SIZE} runs): ", end="")
    PrintTimeSet(timeset500)
    print(f"{size1000}x{size1000} multiplication times ({RUNS_PER_SIZE} runs): ", end="")
    PrintTimeSet(timeset1000)
    print(f"{size2000}x{size2000} multiplication times ({RUNS_PER_SIZE} runs): ", end="")
    PrintTimeSet(timeset2000)

    # Join the sets and output to CSV
    all_times = joinTimeSets(timeset500, timeset1000, timeset2000)
    ResultSetToCSV(all_times, "./Python/Python_NxN_Results_Table.csv")

    print("NxN Python Program Finished.")

if __name__ == "__main__":
    main()