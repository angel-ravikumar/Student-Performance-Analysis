# Student Performance Analysis
import pandas as pd
import matplotlib.pyplot as plt
import os

def load_data(path="student_scores.csv"):
    return pd.read_csv(path)

def compute_average(df):
    df["Average"] = df[["Math","Science","English"]].mean(axis=1)
    return df

def top_students(df, n=3):
    return df.sort_values("Average", ascending=False).head(n)

def subject_averages(df):
    return df[["Math","Science","English"]].mean()

def attendance_correlation(df):
    return df["Average"].corr(df["Attendance"])

def plot_avg_scores(df, outdir="plots"):
    os.makedirs(outdir, exist_ok=True)
    plt.figure(figsize=(8,5))
    plt.bar(df["Name"], df["Average"])
    plt.title("Average Scores by Student")
    plt.xlabel("Student")
    plt.ylabel("Average Score")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    out_path = os.path.join(outdir, "average_scores.png")
    plt.savefig(out_path)
    plt.close()
    return out_path

def plot_subject_averages(df, outdir="plots"):
    os.makedirs(outdir, exist_ok=True)
    subj = ["Math","Science","English"]
    vals = [df[s].mean() for s in subj]
    plt.figure(figsize=(6,4))
    plt.bar(subj, vals)
    plt.title("Subject-wise Average Scores")
    plt.xlabel("Subject")
    plt.ylabel("Average Score")
    plt.tight_layout()
    out_path = os.path.join(outdir, "subject_averages.png")
    plt.savefig(out_path)
    plt.close()
    return out_path

def save_summary(df, outdir="output"):
    os.makedirs(outdir, exist_ok=True)
    summary_path = os.path.join(outdir, "summary.csv")
    df.to_csv(summary_path, index=False)
    return summary_path

if __name__ == "__main__":
    df = load_data("student_scores.csv")
    df = compute_average(df)
    print("Top students:")
    print(top_students(df, n=3)[["Name","Average"]])
    print("\nSubject averages:")
    print(subject_averages(df))
    print("\nAttendance vs Average correlation:", attendance_correlation(df))
    p1 = plot_avg_scores(df)
    p2 = plot_subject_averages(df)
    s = save_summary(df)
    print(f"Plots saved: {p1}, {p2}")
    print(f"Summary saved: {s}")
