from data_loader import load_data, explore_data
from data_processor import (
    add_average_score,
    add_performance,
    show_student_performance,
    check_duplicates,
    create_group_dataframes,
    show_group_dataframes,
)
from data_analyzer import (
    show_student_filtering,
    show_student_sorting,
    show_student_age_and_score_filtering,
    show_subject_statistics,
    show_group_comparison,
    create_report,
    show_report,
    save_report,
)


def main():
    # Data loading and exploration
    df = load_data()
    explore_data(df)

    # Data processing
    df = add_average_score(df)
    df = add_performance(df)

    show_student_performance(df)
    check_duplicates(df)

    groups = create_group_dataframes(df)
    show_group_dataframes(groups)

    # Data analysis
    show_student_filtering(df)
    show_student_sorting(df)
    show_student_age_and_score_filtering(df)
    show_subject_statistics(df)
    show_group_comparison(df)

    # Report generation and saving
    report = create_report(df)
    show_report(report)
    save_report(report)


if __name__ == "__main__":
    main()
