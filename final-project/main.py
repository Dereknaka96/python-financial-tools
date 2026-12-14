from data_loader import load_subsidiaries
from validation import validate_all
from finance_utils import calculate_cities, calculate_group, add_revenue_shares
from risk_flags import check_red_flags
from report_writer import build_report, build_problems_report, write_report

INPUT_FILE = "subsidiaries.csv"                                    # 📌
OUTPUT_FILE = "report.txt"


def main():
    cards, load_problems = load_subsidiaries(INPUT_FILE)           # 1️⃣ station 1

    problems = load_problems + validate_all(cards)                 # 2️⃣ station 2
    if not cards:
        problems.append("No subsidiaries found in the input file")

    if problems:                                                   # 3️⃣ the big decision
        write_report(build_problems_report(problems), OUTPUT_FILE)
        print(f"Data problems found. See {OUTPUT_FILE}.")
        return

    cities = calculate_cities(cards)                               # 4️⃣ stations 3–5
    group = calculate_group(cities)
    cities = add_revenue_shares(cities, group)

    flags = check_red_flags(cities)                                # 5️⃣ station 6

    write_report(build_report(group, cities, flags), OUTPUT_FILE)  # 6️⃣ station 7
    print(f"Report written to {OUTPUT_FILE}: {len(cities)} cities, {len(flags)} red flags.")


if __name__ == "__main__":
    main()