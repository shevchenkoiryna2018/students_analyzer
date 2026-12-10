SUBJECTS = ["python", "sql", "html", "mathematics"]


def add_average_score(df):
    df["average_score"] = df[SUBJECTS].mean(axis=1)
    return df


def get_performance(score):
    if score >= 90:
        return "Excellent"
    elif score >= 75:
        return "Good"
    elif score >= 60:
        return "Satisfactory"
    else:
        return "Poor"


def add_performance(df):
    df["performance"] = df["average_score"].apply(get_performance)
    return df


def show_student_performance(df):
    print("-" * 60)
    print("Student average scores and performance")
    print("-" * 60)

    print(
        df[["id", "name", "average_score", "performance"]]
        .to_string(float_format="{:.2f}".format)
    )

    print(f"""
Number of students by performance:
{df["performance"].value_counts()}
""")


def check_duplicates(df):
    print("-" * 60)
    print("Duplicate records analysis")
    print("-" * 60)

    print(f"""
Number of duplicate records: {df.duplicated().sum()}
""")


def create_group_dataframes(df):
    groups = {}

    for group_name, group_df in df.groupby("group"):
        groups[group_name] = group_df.copy()

    return groups


def show_group_dataframes(groups):
    print("-" * 60)
    print("Student group dataframes")
    print("-" * 60)

    for group_name, group_df in groups.items():
        print(f"""
Group {group_name}:
{group_df.to_string(float_format="{:.2f}".format)}

DataFrame shape: {group_df.shape}
""")
