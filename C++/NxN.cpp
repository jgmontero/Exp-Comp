#include <iostream>
#include <vector>
#include <chrono>
#include <fstream>
#include <random>
#include <iomanip>
#include <algorithm> // For std::min/max if needed, though not used here

// Type alias for a 2D matrix stored contiguously in a single vector
using Matrix = std::vector<int>;

// Constants
const int ARRAY_BATCH_SIZE = 10;
const int RUNS_PER_SIZE = 10;
const int MIN_VAL = -50000000;
const int MAX_VAL = 50000000;
const int RANGE = 100000000; // Max - Min

// Global random engine and distribution
std::default_random_engine generator(std::chrono::system_clock::now().time_since_epoch().count());
std::uniform_int_distribution<int> distribution(MIN_VAL, MAX_VAL);

// --- Core Functionality ---

// MatrixGenerator now returns a single contiguous vector
Matrix FixedSizeRandomValuesCuadraticMatrixGenerator(int n)
{
    // Allocate contiguous memory for n*n elements
    Matrix matrix(n * n); 
    
    for (int i = 0; i < n * n; ++i)
    {
        matrix[i] = distribution(generator);
    }
    return matrix;
}

// Multiplication function using contiguous memory access and improved loop order (optional optimization)
// The key improvement is (i * n + k) and (k * n + j) for better cache use.
Matrix CuadraticMaxtrixMultiplication(const Matrix& A, const Matrix& B, int n)
{
    Matrix C(n * n, 0); // Initialize C with n*n zeros

    // The loop order i-k-j is often better for performance than i-j-k
    // because A[i][k] (A[i*n + k]) and C[i][j] (C[i*n + j]) have better cache locality.
    // B[k][j] (B[k*n + j]) is still the striding factor, but the other two dominate.
    for (int i = 0; i < n; ++i)
    {
        for (int k = 0; k < n; ++k)
        {
            int val_A = A[i * n + k]; // Access A[i][k] only once per inner loop
            for (int j = 0; j < n; ++j)
            {
                // C[i][j] += A[i][k] * B[k][j]
                C[i * n + j] += val_A * B[k * n + j];
            }
        }
    }
    return C;
}

// Generates a vector of Matrix objects (vector<Matrix>)
std::vector<Matrix> MatrixArrayBatchGenerator(int n, int matrix_size)
{
    std::vector<Matrix> array;
    array.reserve(n);
    for (int i = 0; i < n; ++i)
    {
        array.push_back(FixedSizeRandomValuesCuadraticMatrixGenerator(matrix_size));
    }
    return array;
}

// --- Timing and Utility Functions ---

double MatrixRandomSelectionMultiplicationTime(const std::vector<Matrix>& matrix_array, int matrix_size)
{
    auto start = std::chrono::high_resolution_clock::now(); 

    // Use the modern std::uniform_int_distribution for random index selection
    std::uniform_int_distribution<int> index_dist(0, ARRAY_BATCH_SIZE - 1);
    
    // Perform multiplication
    CuadraticMaxtrixMultiplication(
        matrix_array[index_dist(generator)], 
        matrix_array[index_dist(generator)], 
        matrix_size
    );

    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> duration = end - start; 

    return duration.count();
}

std::vector<double> MatrixRandomSelectionMultiplicationTimeSetRuns(const std::vector<Matrix>& matrix_array, int matrix_size)
{
    std::vector<double> timeset;
    timeset.reserve(RUNS_PER_SIZE);
    for (int i = 0; i < RUNS_PER_SIZE; ++i)
    {
        timeset.push_back(MatrixRandomSelectionMultiplicationTime(matrix_array, matrix_size));
    }
    return timeset;
}

std::vector<double> joinTimeSets(const std::vector<double>& set1, const std::vector<double>& set2, const std::vector<double>& set3)
{
    std::vector<double> result;
    result.reserve(set1.size() + set2.size() + set3.size());
    result.insert(result.end(), set1.begin(), set1.end());
    result.insert(result.end(), set2.begin(), set2.end());
    result.insert(result.end(), set3.begin(), set3.end());
    return result;
}

void ResultSetToCSV(const std::vector<double>& timeset, const std::string& filename)
{
    std::ofstream file(filename);
    if (file.is_open())
    {
        file << "Run,Time,Size\n";
        for (size_t i = 0; i < timeset.size(); ++i)
        {
            int size;
            if (i < RUNS_PER_SIZE) {
                size = 500;
            } else if (i < RUNS_PER_SIZE * 2) {
                size = 1000;
            } else {
                size = 2000;
            }
            // Use std::fixed and std::setprecision for clean output
            file << (i + 1) << "," << std::fixed << std::setprecision(6) << timeset[i] << "," << size << "\n";
        }
        file.close();
        std::cout << "Results saved to " << filename << std::endl;
    }
    else
    {
        std::cerr << "Unable to open file " << filename << std::endl; // Use cerr for error output
    }
}

void PrintTimeSet(const std::vector<double>& timeset)
{
    std::cout << "\nTime set:" << std::endl;
    for (double t : timeset)
    {
        std::cout << std::fixed << std::setprecision(6) << t << " ";
    }
    std::cout << "\n" << std::endl;
}

// --- Main Execution ---

int main()
{
    std::cout << "NxN C++ Program Initialized (Optimized Contiguous Memory)." << std::endl;

    // --- 500x500 Matrices ---
    const int size500 = 500;
    std::cout << size500 << "x" << size500 << " matrix set generation started" << std::endl;

    auto start_gen500 = std::chrono::high_resolution_clock::now(); 
    std::vector<Matrix> matrix500 = MatrixArrayBatchGenerator(ARRAY_BATCH_SIZE, size500); 
    auto end_gen500 = std::chrono::high_resolution_clock::now(); 

    std::chrono::duration<double> duration500 = end_gen500 - start_gen500; 

    std::cout << " " << size500 << "x" << size500 << " matrix set generation took " << duration500.count() << " seconds." << std::endl;
    
    std::cout << "Starting random selection and multiplication of " << RUNS_PER_SIZE << " runs for " << size500 << "x" << size500 << " matrices." << std::endl;
    std::vector<double> timeset500 = MatrixRandomSelectionMultiplicationTimeSetRuns(matrix500, size500);

    // No manual memory cleanup needed for std::vector

    // --- 1000x1000 Matrices ---
    const int size1000 = 1000;
    std::cout << " 1000x1000 matrix generation started" << std::endl;

    auto start_gen1000 = std::chrono::high_resolution_clock::now(); 
    std::vector<Matrix> matrix1000 = MatrixArrayBatchGenerator(ARRAY_BATCH_SIZE, size1000); 
    auto end_gen1000 = std::chrono::high_resolution_clock::now(); 

    std::chrono::duration<double> duration1000 = end_gen1000 - start_gen1000; 

    std::cout << "Matrix set generation took " << duration1000.count() << " seconds." << std::endl;

    std::cout << "Starting random selection and multiplication of " << RUNS_PER_SIZE << " runs for " << size1000 << "x" << size1000 << " matrices." << std::endl;
    std::vector<double> timeset1000 = MatrixRandomSelectionMultiplicationTimeSetRuns(matrix1000, size1000);

    // --- 2000x2000 Matrices ---
    const int size2000 = 2000;
    std::cout << " 2000x2000 matrix generation started" << std::endl;

    auto start_gen2000 = std::chrono::high_resolution_clock::now(); 
    std::vector<Matrix> matrix2000 = MatrixArrayBatchGenerator(ARRAY_BATCH_SIZE, size2000); 
    auto end_gen2000 = std::chrono::high_resolution_clock::now(); 

    std::chrono::duration<double> duration2000 = end_gen2000 - start_gen2000; 

    std::cout << "Matrix set generation took " << duration2000.count() << " seconds." << std::endl;

    std::cout << "Starting random selection and multiplication of " << RUNS_PER_SIZE << " runs for " << size2000 << "x" << size2000 << " matrices." << std::endl;
    std::vector<double> timeset2000 = MatrixRandomSelectionMultiplicationTimeSetRuns(matrix2000, size2000);

    // --- Final Results ---
    std::cout << "500x500 multiplication times (" << RUNS_PER_SIZE << " runs): ";
    PrintTimeSet(timeset500);
    std::cout << "1000x1000 multiplication times (" << RUNS_PER_SIZE << " runs): ";
    PrintTimeSet(timeset1000);
    std::cout << "2000x2000 multiplication times (" << RUNS_PER_SIZE << " runs): ";
    PrintTimeSet(timeset2000);

    std::vector<double> all_times = joinTimeSets(timeset500, timeset1000, timeset2000);
    ResultSetToCSV(all_times, "C++_NxN_Results_Table_Optimized.csv");

    std::cout << "NxN C++ Program Finished." << std::endl;
    return 0;
}