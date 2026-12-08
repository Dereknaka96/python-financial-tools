from data_loader import load_companies
from report_writer import write_csv_report, print_table

def main(): 
    portfolio = load_companies("companies.csv")

    if len(portfolio) == 0:
        print("No data to report.")
        return
    else: 
        print_table(portfolio)
        write_csv_report(portfolio, "report.csv")
        print(f"Report saved to report.csv ({len(portfolio)} companies)")

if __name__ == "__main__":
    main()