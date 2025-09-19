# Student Performance Analysis

A beginner-friendly Python project that analyzes student exam scores using Pandas and Matplotlib.

## What it does
- Reads `student_scores.csv`
- Computes average scores for each student
- Identifies top performers
- Calculates subject-wise averages
- Plots charts and saves them in the `plots/` folder
- Exports a `output/summary.csv` with averages added

## Files
- `student_scores.csv` - sample dataset
- `student_analysis.py` - main script
- `requirements.txt` - Python dependencies

## How to run
1. (Optional) Create and activate a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate   # Windows
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the analysis:
   ```
   python student_analysis.py
   ```

## Next steps / improvements
- Add a Jupyter notebook with step-by-step analysis
- Create interactive dashboard using Streamlit
- Include more datasets and statistical analyses
