# analysis_script.py (FINAL FIXED VERSION based on provided CSV structure)
# Performs advanced statistical analysis (ANOVA, Tukey HSD) and generates a plot.

import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.formula.api import ols
from statsmodels.stats.multicomp import pairwise_tukeyhsd
import matplotlib.pyplot as plt
import seaborn as sns
import argparse
import sys
import os

def run_analysis(input_file, output_prefix, time_index): 
    """
    Reads combined data, performs ANOVA and Tukey HSD tests, and generates a plot.
    
    Args:
        input_file (str): Path to the combined CSV file.
        output_prefix (str): Base path for output files (report, tukey, plot).
        time_index (int): This argument is kept but ignored for robustness.
    """
    
    # --- Robust Setup based on CSV output: Source,Run,Time,Size ---
    TIME_COLUMN = 'Time'
    GROUP_COLUMN = 'Source'

    print(f"Reading data from: {input_file}")
    
    try:
        # CRITICAL FIX: Skip the first line (START OF REPORT)
        # The true CSV header (Source,Run,Time,Size) is on the second line (index 1).
        df = pd.read_csv(input_file, skiprows=1, header=0)
    except Exception as e:
        print(f"Error reading input CSV: {e}")
        sys.exit(1)
    
    # Clean up the separator lines (e.g., '--- DATA FROM: C++ ---')
    # Filter out rows where the 'Source' column contains the 'DATA FROM:' string.
    df = df[~df[GROUP_COLUMN].astype(str).str.contains('DATA FROM:', na=False)]
    
    # Ensure the time column is numeric and drop any rows where it failed conversion (missing data)
    df[TIME_COLUMN] = pd.to_numeric(df[TIME_COLUMN], errors='coerce')
    df = df.dropna(subset=[TIME_COLUMN, GROUP_COLUMN])
    
    # --- 1. Descriptive Statistics ---
    summary = df.groupby(GROUP_COLUMN)[TIME_COLUMN].agg(['count', 'min', 'max', 'mean', 'std']).reset_index()
    
    # --- 2. ANOVA (Analysis of Variance) ---
    if len(df) < 5 or len(df[GROUP_COLUMN].unique()) < 2:
        anova_report = "Not enough unique groups or data points for meaningful ANOVA."
    else:
        try:
            # Use OLS (Ordinary Least Squares) for ANOVA
            formula = f'{TIME_COLUMN} ~ C({GROUP_COLUMN})'
            model = ols(formula, data=df).fit()
            anova_table = sm.stats.anova_lm(model, typ=2)
            
            # Format the ANOVA table nicely
            anova_report = f"--- ANOVA (Type II) on {TIME_COLUMN} by {GROUP_COLUMN} ---\n"
            anova_report += anova_table.to_string()
        except Exception as e:
            anova_report = f"ANOVA calculation failed: {e}"

    # Combine Descriptive and ANOVA reports
    final_report_content = "--- Descriptive Statistics ---\n"
    final_report_content += summary.to_string(index=False) + "\n\n"
    final_report_content += anova_report
    
    # --- 3. Tukey HSD (Post-hoc Comparison) ---
    if len(df[GROUP_COLUMN].unique()) > 1 and len(df) > 2:
        try:
            tukey_results = pairwise_tukeyhsd(endog=df[TIME_COLUMN], groups=df[GROUP_COLUMN], alpha=0.05)
            tukey_report_content = "--- Tukey HSD Post-hoc Comparison (Alpha=0.05) ---\n"
            tukey_report_content += tukey_results.summary().as_text()
        except Exception as e:
            tukey_report_content = f"Tukey HSD calculation failed: {e}"
    else:
        tukey_report_content = "Tukey HSD skipped: Not enough groups or observations."

    
    # --- 4. Mean Plot with Confidence Intervals ---
    plt.figure(figsize=(10, 6))
    
    # Create the mean plot with 95% confidence intervals
    sns.barplot(x=GROUP_COLUMN, y=TIME_COLUMN, data=df, errorbar=('ci', 95)) 
    
    plt.title(f'Mean Execution Time by Language (95% CI)')
    plt.xlabel('Language')
    plt.ylabel(TIME_COLUMN)
    plt.tight_layout()
    
    # --- 5. Write Outputs ---
    
    # Ensure the directory is created before writing files
    output_dir = os.path.dirname(output_prefix)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # Main Report (Stats + ANOVA)
    report_path = output_prefix + "_stats_report.txt"
    with open(report_path, 'w') as f:
        f.write(final_report_content)
    print(f"Wrote main statistical report to: {report_path}")

    # Tukey HSD Report
    tukey_path = output_prefix + "_tukey_hsd_report.txt"
    with open(tukey_path, 'w') as f:
        f.write(tukey_report_content)
    print(f"Wrote Tukey HSD report to: {tukey_path}")

    # Plot
    plot_path = output_prefix + "_mean_ci_plot.png"
    plt.savefig(plot_path)
    print(f"Wrote mean plot to: {plot_path}")
    
    print("\nAnalysis Complete. Job 1 should now be marked as complete by Snakemake.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Performs ANOVA and Tukey HSD on benchmark data.")
    parser.add_argument("--input", required=True, help="Path to the combined CSV file.")
    parser.add_argument("--output-prefix", required=True, help="Base path for output files (e.g., /app/results/final_report).")
    parser.add_argument("--time-index", type=int, required=True, help="0-based column index for the execution time data (used for context, but column name is preferred).")
    
    args = parser.parse_args()
    
    # Run the main function
    run_analysis(args.input, args.output_prefix, args.time_index)