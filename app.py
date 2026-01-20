import os
import pandas as pd
from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'supersecretkey_homology'
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def filter_blast_results(filepath):
    # Try reading as CSV first, then TSV
    try:
        df = pd.read_csv(filepath)
        if len(df.columns) < 2:
            # If only 1 column, maybe it's TSV
            df = pd.read_csv(filepath, sep='\t')
    except Exception as e:
        raise ValueError(f"Could not read file: {e}")

    # Normalize column names to lowercase for easier matching
    df.columns = [c.lower().strip() for c in df.columns]
    
    # Identify Identity and Coverage columns
    # Common names: 'pident', 'identity', '% identity'
    # Common names: 'qcovs', 'coverage', '% coverage', 'query coverage'
    
    ident_col = next((c for c in df.columns if 'ident' in c), None)
    cov_col = next((c for c in df.columns if 'cov' in c), None)
    
    if not ident_col or not cov_col:
        raise ValueError(f"Could not identify 'Identity' or 'Coverage' columns. Found: {list(df.columns)}")
    
    # Filter: > 40% Identity AND > 80% Coverage
    # Ensure columns are numeric
    df[ident_col] = pd.to_numeric(df[ident_col], errors='coerce')
    df[cov_col] = pd.to_numeric(df[cov_col], errors='coerce')
    
    # Drop rows with NaN in these columns
    df = df.dropna(subset=[ident_col, cov_col])
    
    filtered_df = df[
        (df[ident_col] > 40.0) & 
        (df[cov_col] > 80.0)
    ]
    
    # Convert back to list of dicts for template
    # We want to preserve the original column names for display, but we lowercased them.
    # It's fine, we can just display the lowercased ones or capitalize them in template.
    
    return filtered_df.to_dict(orient='records'), list(df.columns)

@app.route('/', methods=['GET', 'POST'])
def index():
    results = None
    columns = None
    if request.method == 'POST':
        if 'blast_file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        file = request.files['blast_file']
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            try:
                results, columns = filter_blast_results(filepath)
                flash(f"Filtered {len(results)} results from uploaded file.")
            except Exception as e:
                flash(f'Error processing file: {str(e)}')
                
    return render_template('index.html', results=results, columns=columns)

if __name__ == '__main__':
    app.run(debug=True, port=5002)
