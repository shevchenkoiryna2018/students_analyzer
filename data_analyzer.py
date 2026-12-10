import pandas as pd

from data_loader import BASE_DIR
from data_processor import SUBJECTS


REPORT_FILE = BASE_DIR / "output" / "students_report.csv"


def find_high_scoring_students(df):
    return df[df["average_score"] > 85]


def find_students_with_low_scores(df):
    return df[(df[SUBJECTS] < 60).any(axis=1)]


def find_students_with_low_attendance(df):
    return df[df["attendance"] < 80]


def sort_students_by_score(df):
    return df.sort_values(
        by="average_score",
        ascending=False,
        kind="stable"
    )


def find_top_students(df):
    return sort_students_by_score(df).head(3)


def find_students_by_age_and_score(df):
    return df[
        df["age"].between(18, 20)
        & (df["average_score"] > 80)
    ]


def analyze_subject_statistics(df):
    return df[SUBJECTS].describe()


def calculate_subject_modes(df):
    return df[SUBJECTS].mode()


def calculate_subject_variance(df):
    return df[SUBJECTS].var()


def compare_groups(df):
    columns = SUBJECTS + ["average_score", "attendance"]
    return df.groupby("group")[columns].mean()


def create_report(df):
    subject_means = df[SUBJECTS].mean()

    report = pd.DataFrame({
        "indicator": [
            "Total number of students",
            "Number of groups",
            "Overall average score",
            "Best subject",
            "Most difficult subject",
            "Best student",
            "Average attendance"
        ],
        "value": [
            len(df),
            df["group"].nunique(),
            f'{df["average_score"].mean():.2f}',
            subject_means.idxmax(),
            subject_means.idxmin(),
            df.loc[df["average_score"].idxmax(), "name"],
            f'{df["attendance"].mean():.2f}'
        ]
    })

    return report


def save_report(report):
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    report.to_csv(
        REPORT_FILE,
        index=False,
        encoding="utf-8"
    )

    print(f"Report saved successfully: {REPORT_FILE}")


def show_student_filtering(df):
    print("-" * 60)
    print("Student filtering")
    print("-" * 60)

    print(f"""
Students with average score above 85:
{find_high_scoring_students(df).to_string(float_format="{:.2f}".format)}

Students with at least one subject score below 60:
{find_students_with_low_scores(df).to_string(float_format="{:.2f}".format)}

Students with attendance below 80%:
{find_students_with_low_attendance(df).to_string(float_format="{:.2f}".format)}
""")


def show_student_sorting(df):
    print("-" * 60)
    print("Student sorting and top results")
    print("-" * 60)

    print(f"""
Students sorted by average score:
{sort_students_by_score(df).to_string(float_format="{:.2f}".format)}

Top 3 students:
{find_top_students(df).to_string(float_format="{:.2f}".format)}
""")


def show_student_age_and_score_filtering(df):
    print("-" * 60)
    print("Student age and score filtering")
    print("-" * 60)

    print(f"""
Students aged 18-20 with average score above 80:
{find_students_by_age_and_score(df).to_string(float_format="{:.2f}".format)}
""")


def show_subject_statistics(df):
    print("-" * 60)
    print("Subject statistical analysis")
    print("-" * 60)

    print(f"""
Descriptive statistics:
{analyze_subject_statistics(df).to_string(float_format="{:.2f}".format)}

Mode:
{calculate_subject_modes(df).to_string(float_format="{:.0f}".format, na_rep="-")}

Variance:
{calculate_subject_variance(df).to_string(float_format="{:.2f}".format)}
""")


def show_group_comparison(df):
    print("-" * 60)
    print("Student group comparison")
    print("-" * 60)

    print(f"""
Average scores and attendance by group:
{compare_groups(df).to_string(float_format="{:.2f}".format)}
""")


def show_report(report):
    print("-" * 60)
    print("Student summary report")
    print("-" * 60)

    print(report.to_string(index=False))
    print()
