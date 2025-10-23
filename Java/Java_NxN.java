import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Random;

public class Java_NxN {

    private static final Random random = new Random();
    private static final int ARRAY_SIZE_BATCH = 10;
    private static final int RUN_COUNT = 10;

    // Generates an N x N matrix filled with random values
    public static int[][] fixedSizeRandomValuesCuadraticMatrixGenerator(int n) {
        int[][] matrix = new int[n][n];
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                // Generate random values between -50,000,000 and 50,000,000
                // rand.nextInt(100,000,000) generates [0, 99,999,999]
                matrix[i][j] = random.nextInt(100000000) - 50000000;
            }
        }
        return matrix;
    }

    // Prints a quadratic matrix (optional, kept for completeness)
    public static void printCuadraticMatrix(int[][] matrix, int n) {
        System.out.println("Matrix:");
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                System.out.print(matrix[i][j] + " ");
            }
            System.out.println();
        }
    }

    // Performs C = A * B matrix multiplication
    public static int[][] cuadraticMaxtrixMultiplication(int[][] A, int[][] B, int n) {
        int[][] C = new int[n][n];
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                C[i][j] = 0;
                for (int k = 0; k < n; ++k) {
                    C[i][j] += A[i][k] * B[k][j];
                }
            }
        }
        return C;
    }

    // Generates an array of 'n' quadratic matrices of 'matrix_size'
    public static int[][][] matrixArrayBatchGenerator(int n, int matrix_size) {
        int[][][] array = new int[n][][];
        for (int i = 0; i < n; ++i) {
            array[i] = fixedSizeRandomValuesCuadraticMatrixGenerator(matrix_size);
        }
        return array;
    }

    // Multiplies two randomly selected matrices from the array and returns the execution time in seconds
    public static double matrixRandomSelectionMultiplicationTime(int[][][] matrix_array, int matrix_size) {
        long start = System.nanoTime(); // Start timing

        // Note: The C++ code uses 'rand() % 10', so we assume matrix_array has 10 elements.
        cuadraticMaxtrixMultiplication(
            matrix_array[random.nextInt(ARRAY_SIZE_BATCH)],
            matrix_array[random.nextInt(ARRAY_SIZE_BATCH)],
            matrix_size
        );

        long end = System.nanoTime(); // End timing

        // Calculate duration and convert nanoseconds to seconds (double)
        return (end - start) / 1_000_000_000.0;
    }

    // Runs the multiplication timing 'RUN_COUNT' times and returns the set of times
    public static double[] matrixRandomSelectionMultiplicationTimeSetRuns(int[][][] matrix_array, int matrix_size) {
        double[] timeset = new double[RUN_COUNT];
        for (int i = 0; i < RUN_COUNT; ++i) {
            timeset[i] = matrixRandomSelectionMultiplicationTime(matrix_array, matrix_size);
        }
        return timeset;
    }

    // Joins three time sets into a single result array
    public static double[] joinTimeSets(double[] set1, double[] set2, double[] set3) {
        double[] result = new double[set1.length + set2.length + set3.length];
        System.arraycopy(set1, 0, result, 0, set1.length);
        System.arraycopy(set2, 0, result, set1.length, set2.length);
        System.arraycopy(set3, 0, result, set1.length + set2.length, set3.length);
        return result;
    }

    // Writes the time set results to a CSV file
    public static void resultSetToCSV(double[] timeset, String filename) {
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(filename))) {
            writer.write("Run,Time,Size\n");

            // Since Java doesn't require explicit cleanup, we'll determine the size based on the index
            for (int i = 0; i < timeset.length; ++i) {
                int size;
                if (i < RUN_COUNT) {
                    size = 500;
                } else if (i < RUN_COUNT * 2) {
                    size = 1000;
                } else {
                    size = 2000;
                }
                
                // Write run number (i+1), time, and size
                writer.write((i + 1) + "," + timeset[i] + "," + size + "\n");
            }
            System.out.println("Results saved to " + filename);
        } catch (IOException e) {
            System.out.println("Unable to open or write to file " + filename);
            e.printStackTrace();
        }
    }

    // Prints a time set (optional, kept for completeness)
    public static void printTimeSet(double[] timeset) {
        System.out.println("\nTime set:");
        for (double time : timeset) {
            System.out.print(time + " ");
        }
        System.out.println("\n");
    }

    public static void main(String[] args) {
        System.out.println("NxN Java Program Initialized.");

        // --- 500x500 Matrices ---
        int size500 = 500;
        System.out.println(size500 + "x" + size500 + " matrix set generation started");

        long start500 = System.nanoTime();
        int[][][] matrix500 = matrixArrayBatchGenerator(ARRAY_SIZE_BATCH, size500);
        long end500 = System.nanoTime();
        double duration500 = (end500 - start500) / 1_000_000_000.0;

        System.out.println(" " + size500 + "x" + size500 + " matrix set generation took " + duration500 + " seconds.");
        System.out.println(" " + size500 + "x" + size500 + " matrix generation completed.");

        System.out.println("Starting random selection and multiplication of " + RUN_COUNT + " runs for " + size500 + "x" + size500 + " matrices.");
        double[] timeset500 = matrixRandomSelectionMultiplicationTimeSetRuns(matrix500, size500);

        // NOTE: No explicit memory cleanup (delete[]) is required in Java. The arrays
        // will be eligible for garbage collection once no longer referenced.
        // For performance, we set the reference to null to hint to the GC.
        matrix500 = null;

        // --- 1000x1000 Matrices ---
        int size1000 = 1000;
        System.out.println(" " + size1000 + "x" + size1000 + " matrix generation started");

        long start1000 = System.nanoTime();
        int[][][] matrix1000 = matrixArrayBatchGenerator(ARRAY_SIZE_BATCH, size1000);
        long end1000 = System.nanoTime();
        double duration1000 = (end1000 - start1000) / 1_000_000_000.0;

        System.out.println(" " + size1000 + "x" + size1000 + " matrix set generation took " + duration1000 + " seconds.");
        System.out.println(" " + size1000 + "x" + size1000 + " matrix generation completed.");

        System.out.println("Starting random selection and multiplication of " + RUN_COUNT + " runs for " + size1000 + "x" + size1000 + " matrices.");
        double[] timeset1000 = matrixRandomSelectionMultiplicationTimeSetRuns(matrix1000, size1000);
        matrix1000 = null;

        // --- 2000x2000 Matrices ---
        int size2000 = 2000;
        System.out.println(" " + size2000 + "x" + size2000 + " matrix generation started");

        long start2000 = System.nanoTime();
        int[][][] matrix2000 = matrixArrayBatchGenerator(ARRAY_SIZE_BATCH, size2000);
        long end2000 = System.nanoTime();
        double duration2000 = (end2000 - start2000) / 1_000_000_000.0;

        System.out.println(" " + size2000 + "x" + size2000 + " matrix set generation took " + duration2000 + " seconds.");
        System.out.println(" " + size2000 + "x" + size2000 + " matrix generation completed.");

        System.out.println("Starting random selection and multiplication of " + RUN_COUNT + " runs for " + size2000 + "x" + size2000 + " matrices.");
        double[] timeset2000 = matrixRandomSelectionMultiplicationTimeSetRuns(matrix2000, size2000);
        matrix2000 = null;

        // --- Final Results ---
        System.out.print(size500 + "x" + size500 + " multiplication times (" + RUN_COUNT + " runs): ");
        printTimeSet(timeset500);
        System.out.print(size1000 + "x" + size1000 + " multiplication times (" + RUN_COUNT + " runs): ");
        printTimeSet(timeset1000);
        System.out.print(size2000 + "x" + size2000 + " multiplication times (" + RUN_COUNT + " runs): ");
        printTimeSet(timeset2000);

        // Join the sets and output to CSV
        double[] all_times = joinTimeSets(timeset500, timeset1000, timeset2000);
        resultSetToCSV(all_times, "Java_NxN_Results_Table.csv");

        // The time set arrays are also eligible for GC once the program ends or the
        // references go out of scope, but we don't need explicit 'delete[]'.

        System.out.println("NxN Java Program Finished.");
    }
}