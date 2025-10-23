package main

import (
	"fmt"
	"math/rand" 
	"os"
	"strings"
	"time"
)

// Constants
const ArrayBatchSize = 10
const RunsPerSize = 10
const MinValue = -50000000
const MaxValue = 50000000
const Range = 100000000 

func FixedSizeRandomValuesCuadraticMatrixGenerator(n int) [][]int {
	matrix := make([][]int, n)
	for i := 0; i < n; i++ {
		matrix[i] = make([]int, n)
		for j := 0; j < n; j++ {
			// Use rand.Intn()
			matrix[i][j] = rand.Intn(Range) + MinValue
		}
	}
	return matrix
}

func PrintCuadraticMatrix(matrix [][]int) {
	fmt.Println("Matrix:")
	for i := 0; i < len(matrix); i++ {
		for j := 0; j < len(matrix[i]); j++ {
			fmt.Printf("%d ", matrix[i][j])
		}
		fmt.Println()
	}
}

func CuadraticMaxtrixMultiplication(A, B [][]int, n int) [][]int {
	C := make([][]int, n)
	for i := 0; i < n; i++ {
		C[i] = make([]int, n)
		for j := 0; j < n; j++ {
			C[i][j] = 0
			for k := 0; k < n; k++ {
				C[i][j] += A[i][k] * B[k][j]
			}
		}
	}
	return C
}

func MatrixArrayBatchGenerator(n int, matrixSize int) [][][]int {
	array := make([][][]int, n)
	for i := 0; i < n; i++ {
		array[i] = FixedSizeRandomValuesCuadraticMatrixGenerator(matrixSize)
	}
	return array
}

func MatrixRandomSelectionMultiplicationTime(matrixArray [][][]int, matrixSize int) float64 {
	start := time.Now()

	// Use rand.Intn()
	idx1 := rand.Intn(ArrayBatchSize)
	idx2 := rand.Intn(ArrayBatchSize)

	CuadraticMaxtrixMultiplication(matrixArray[idx1], matrixArray[idx2], matrixSize)

	return time.Since(start).Seconds()
}

func MatrixRandomSelectionMultiplicationTimeSetRuns(matrixArray [][][]int, matrixSize int) []float64 {
	timeset := make([]float64, RunsPerSize)
	for i := 0; i < RunsPerSize; i++ {
		timeset[i] = MatrixRandomSelectionMultiplicationTime(matrixArray, matrixSize)
	}
	return timeset
}

func joinTimeSets(set1, set2, set3 []float64) []float64 {
	result := make([]float64, len(set1)+len(set2)+len(set3))
	copy(result, set1)
	copy(result[len(set1):], set2)
	copy(result[len(set1)+len(set2):], set3)

	return result
}

func ResultSetToCSV(timeset []float64, filename string) {
	file, err := os.Create(filename)
	if err != nil {
		fmt.Printf("Unable to create file %s: %v\n", filename, err)
		return
	}
	defer file.Close()

	var sb strings.Builder
	sb.WriteString("Run,Time,Size\n")

	for i, timeVal := range timeset {
		runNum := i + 1
		var size int
		if i < RunsPerSize {
			size = 500
		} else if i < RunsPerSize*2 {
			size = 1000
		} else {
			size = 2000
		}
		
		sb.WriteString(fmt.Sprintf("%d,%.6f,%d\n", runNum, timeVal, size))
	}

	_, err = file.WriteString(sb.String())
	if err != nil {
		fmt.Printf("Error writing to file %s: %v\n", filename, err)
		return
	}

	fmt.Printf("Results saved to %s\n", filename)
}

func PrintTimeSet(timeset []float64) {
	fmt.Println("\n")
	fmt.Println("Time set:")
	for _, t := range timeset {
		fmt.Printf("%.6f ", t)
	}
	fmt.Println("\n")
}

func main() {
	// CRITICAL: Seed the random generator for the older math/rand package
	rand.Seed(time.Now().UnixNano()) 

	fmt.Println("NxN Go Program Initialized (using Debian-compatible Go version).")

	// --- 500x500 Matrices ---
	size500 := 500
	fmt.Printf("%dx%d matrix set generation started\n", size500, size500)

	start500 := time.Now()
	matrix500Array := MatrixArrayBatchGenerator(ArrayBatchSize, size500)
	duration500 := time.Since(start500).Seconds()

	fmt.Printf(" %dx%d matrix set generation took %.6f seconds.\n", size500, size500, duration500)
	fmt.Println(" 500x500 matrix generation completed.")

	fmt.Printf("Starting random selection and multiplication of %d runs for %dx%d matrices.\n", RunsPerSize, size500, size500)
	timeset500 := MatrixRandomSelectionMultiplicationTimeSetRuns(matrix500Array, size500)
	matrix500Array = nil

	// --- 1000x1000 Matrices ---
	size1000 := 1000
	fmt.Printf(" %dx%d matrix generation started\n", size1000, size1000)

	start1000 := time.Now()
	matrix1000Array := MatrixArrayBatchGenerator(ArrayBatchSize, size1000)
	duration1000 := time.Since(start1000).Seconds()

	fmt.Printf("Matrix set generation took %.6f seconds.\n", duration1000)
	fmt.Println("Matrix generation completed.")

	fmt.Printf("Starting random selection and multiplication of %d runs for %dx%d matrices.\n", RunsPerSize, size1000, size1000)
	timeset1000 := MatrixRandomSelectionMultiplicationTimeSetRuns(matrix1000Array, size1000)
	matrix1000Array = nil

	// --- 2000x2000 Matrices ---
	size2000 := 2000
	fmt.Printf(" %dx%d matrix generation started\n", size2000, size2000)

	start2000 := time.Now()
	matrix2000Array := MatrixArrayBatchGenerator(ArrayBatchSize, size2000)
	duration2000 := time.Since(start2000).Seconds()

	fmt.Printf("Matrix set generation took %.6f seconds.\n", duration2000)
	fmt.Println("Matrix generation completed.")

	fmt.Printf("Starting random selection and multiplication of %d runs for %dx%d matrices.\n", RunsPerSize, size2000, size2000)
	timeset2000 := MatrixRandomSelectionMultiplicationTimeSetRuns(matrix2000Array, size2000)
	matrix2000Array = nil

	// --- Final Results ---
	fmt.Printf("%dx%d multiplication times (%d runs): ", size500, size500, RunsPerSize)
	PrintTimeSet(timeset500)
	fmt.Printf("%dx%d multiplication times (%d runs): ", size1000, size1000, RunsPerSize)
	PrintTimeSet(timeset1000)
	fmt.Printf("%dx%d multiplication times (%d runs): ", size2000, size2000, RunsPerSize)
	PrintTimeSet(timeset2000)

	allTimes := joinTimeSets(timeset500, timeset1000, timeset2000)
	ResultSetToCSV(allTimes, "./Go/Go_NxN_Results_Table.csv")

	fmt.Println("NxN Go Program Finished.")
}