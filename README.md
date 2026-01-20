# Bio Homology Filter

## Overview
**Bio Homology Filter** is a Python-based tool designed to automate the screening of BLAST (Basic Local Alignment Search Tool) results. It accepts tabular BLAST output (CSV/TSV) and filters for high-quality homology matches based on strict identity and coverage thresholds.

## Historical Context
> **Note:** This project is a 2024 Python 3 refactor of research logic originally conducted in 2015.

In the original 2015 thesis work, filtering BLAST results was often done manually using Excel or visual inspection of the BLAST web interface. This tool automates the selection criteria defined in Chapter 2 of the thesis, specifically isolating sequences that meet the rigorous homology standards required for further structural modeling.

This tool processes data similar to that shown in **Figure 3.1** of the original thesis, which displayed raw BLAST alignment lists.

## Features
- **Flexible Input**: Accepts CSV or TSV files containing BLAST results.
- **Automated Filtering**: Applies the specific thresholds used in the research:
  - **Identity > 40%**: Ensures significant sequence similarity.
  - **Coverage > 80%**: Ensures the alignment covers the majority of the query sequence.
- **Visual Highlighting**: Displays the passing results in a clean, highlighted table.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/bio-homology-filter.git
   cd bio-homology-filter
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask application:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to `http://127.0.0.1:5002`.

3. Upload a CSV or TSV file containing your BLAST results.
   - **Note**: The file must contain columns identifiable as "Identity" (e.g., `pident`, `identity`) and "Coverage" (e.g., `qcovs`, `coverage`).

4. View the filtered results.

## Methodology
The tool uses the **Pandas** library for efficient data dataframe manipulation. It scans the uploaded file for columns matching "identity" and "coverage" keywords, converts them to numeric types, and applies a boolean mask to filter rows. This ensures that only statistically significant homologs are retained for downstream analysis, replicating the manual curation steps of the original study.

## References
- **Abid, J. (2015).** *BS Bioinformatics Thesis*. (Unpublished).
- **Figure 3.1**: "BLAST results table." (Cited as the example input data format).

### Early Academic Work (2011–2015)
During my BS in Bioinformatics, I worked on structural protein analysis and scripting-based research tooling. While I no longer work in this domain, this period reflects my early research-oriented coding foundation.