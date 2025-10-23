# =================================================================
# ANALYSIS AND ARCHIVING SCRIPT (analyze_and_archive.sh)
#
# This script executes the Python analysis directly, displays the main 
# statistical report, compresses all results, and copies the archive.
# =================================================================

# Configuration
OUTPUT_DIR="/app/results"
REPORT_FILE="${OUTPUT_DIR}/final_analysis_report_stats_report.txt"
ARCHIVE_NAME="analysis_results.tar.gz"
# FIX: Change from '../' to './' (or just remove the prefix) as the script runs from /app/
COMBINED_CSV="./combined_data_with_sources.csv"
ANALYSIS_SCRIPT="./Snakemakefiles/analysis_script.py"
TIME_INDEX=2 # Required by analysis_script.py, though the script ignores it now

echo "--- Starting Final Report and Archiving Steps ---"

# --- 1. Directly Run the Python Analysis Script ---
echo "1. Running Python analysis script directly..."

# Check if the combined CSV file exists before attempting analysis (Line 18)
if [ ! -f "$COMBINED_CSV" ]; then
    echo "ERROR (Line 18): Combined CSV file not found at $COMBINED_CSV. Cannot proceed with analysis."
    exit 1
fi

# The analysis command (starting at Line 24)
python3 "$ANALYSIS_SCRIPT" \
    --input "$COMBINED_CSV" \
    --output-prefix "${OUTPUT_DIR}/final_analysis_report" \
    --time-index "$TIME_INDEX"
    
# Check the exit status of the python command (Line 28)
if [ $? -ne 0 ]; then
    echo "ERROR (Line 24-27): Python analysis script failed to execute or returned an error."
    echo "This is likely due to an issue inside analysis_script.py or a missing Python dependency."
    exit 1
fi

# Check if the main report file was created after the Python run (Line 35)
if [ ! -f "$REPORT_FILE" ]; then
    echo "ERROR (Line 35): Python script ran, but the main output report file ($REPORT_FILE) was not created."
    exit 1
fi

# --- 2. Display the main report contents ---
echo ""
echo "======================================================="
echo "         STATISTICAL ANALYSIS REPORT RESULTS         "
echo "======================================================="
cat "$REPORT_FILE"
echo "======================================================="

# --- 3. Create the Archive (The 'Download' Package) ---
echo "2. Creating the final results archive: ${ARCHIVE_NAME}"

# Change directory to the output folder (Line 50)
cd "$OUTPUT_DIR"
if [ $? -ne 0 ]; then
    echo "ERROR (Line 50): Could not change directory to $OUTPUT_DIR. Exiting."
    exit 1
fi

# Tar and compress the three generated files (Line 55)
tar -czf "$ARCHIVE_NAME" \
    final_analysis_report_stats_report.txt \
    final_analysis_report_tukey_hsd_report.txt \
    final_analysis_report_mean_ci_plot.png
    
# Check the exit status of the tar command (Line 60)
if [ $? -ne 0 ]; then
    echo "ERROR (Line 55-58): Failed to create the tar archive. Check if all three output files exist in $OUTPUT_DIR."
    exit 1
fi

echo "Archive created successfully at ${OUTPUT_DIR}/${ARCHIVE_NAME}"

# --- 4. Copy archive to container root (/app/) ---
# We use 'cp' from the current location (OUTPUT_DIR) up one level (..) (Line 67)
cp "$ARCHIVE_NAME" ..

echo "3. Archive copied to container root (/app/) and saved to host's ./output/ folder."

echo "--- Pipeline Complete ---"
