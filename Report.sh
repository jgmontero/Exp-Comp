#!/bin/bash

# Define output and input files
OUTPUT_FILE="combined_data_with_sources.csv"
INPUT_FILES=("./Results/C++_NxN_Results_Table_Optimized.csv" "./Results/Java_NxN_Results_Table.csv" "./Results/Python_NxN_Results_Table.csv" "./Results/Go_NxN_Results_Table.csv")

# 1. Add a custom header line
echo "--- START OF REPORT: $(date) ---" > "$OUTPUT_FILE"

# 2. Add the header row from the first file (assuming it has headers)
# We capture the header line and prefix it with the new column name "Source".
HEADER_LINE=$(head -n 1 "${INPUT_FILES[0]}")
echo "Source,${HEADER_LINE}" >> "$OUTPUT_FILE"

# 3. Concatenate the data rows from all files, prefixing each line with the language name
for file in "${INPUT_FILES[@]}"; do
    # ----------------------------------------------------------------------
    # FIX: Extract only the language name from the filename.
    # 1. Get the base filename (e.g., C++_NxN_Results_Table_Optimized.csv)
    BASENAME=$(basename "$file")
    
    # 2. Extract the part before the first underscore (e.g., C++)
    # This relies on the file naming convention: LANGUAGE_NxN...
    LANGUAGE_NAME="${BASENAME%%_*}"
    # ----------------------------------------------------------------------
    
    # Add a separator line for clarity
    echo "--- DATA FROM: ${LANGUAGE_NAME} ---" >> "$OUTPUT_FILE"

    # Use 'sed' to:
    # 1d: Delete the first line (the header of the source file).
    # s#^#${LANGUAGE_NAME},#g: Substitute the start of the line (^) with the extracted language name and a comma.
    # NOTE: The '#' delimiter is crucial for handling path separators (/) in the filenames.
    sed "1d; s#^#${LANGUAGE_NAME},#g" "$file" >> "$OUTPUT_FILE"
done

# 4. Add a custom footer line
echo "--- END OF REPORT ---" >> "$OUTPUT_FILE"

echo "Successfully combined ${#INPUT_FILES[@]} files into $OUTPUT_FILE"

#remove the 4 individual reports if it exists
cd ./Results
if [ -f "C++_NxN_Results_Table_Optimized.csv" ]; then
    rm "C++_NxN_Results_Table_Optimized.csv"
fi
if [ -f "Java_NxN_Results_Table.csv" ]; then
    rm "Java_NxN_Results_Table.csv"
fi
if [ -f "Python_NxN_Results_Table.csv" ]; then
    rm "Python_NxN_Results_Table.csv"
fi
if [ -f "Go_NxN_Results_Table.csv" ]; then
    rm "Go_NxN_Results_Table.csv"
fi
cd ..

echo "Removed individual result files from ./Results directory."

echo "--- Combination Complete ---"
echo "Giving all permissions to the output files."
chmod -R 777 "./combined_data_with_sources.csv"