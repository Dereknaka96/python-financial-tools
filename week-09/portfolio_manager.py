from finance_utils import format_percentage, format_ratio

class Company: 
    def __init__(self, name, revenue, ebitda, debt):
        self.name = name
        self.revenue = revenue
        self.ebitda = ebitda
        self.debt = debt

    def margin(self):
        if self.revenue <= 0:
            return "N/A"
        else:
            return self.ebitda / self.revenue

    def debt_ebitda(self):
        if self.ebitda <= 0:
            return "N/A"
        else: 
            return self.debt / self.ebitda

    def summary(self):
        return f"{self.name}: margin {format_percentage(self.margin())}, Debt/Ebitda {format_ratio(self.debt_ebitda())}"

class Portfolio: 
    def __init__(self, name):
        self.name = name
        self.companies = []

    def add_company(self, company):
        self.companies.append(company)

    def total_revenue(self):
        total = 0 
        for c in self.companies:
            total += c.revenue
        return total

    def risky_companies(self):
        risky_list = []
        for c in self.companies:
            if c.debt_ebitda() == "N/A":
                risky_list.append(c.name)
            elif c.debt_ebitda() > 3:
                risky_list.append(c.name)
        return risky_list

    def print_report(self):
        print(self.name)
        for c in self.companies: 
            print(c.summary())
        

if __name__ == "__main__":
    acme = Company("Acme", 100, 25, 50)
    beta = Company("Beta", 250, 30, 120)
    gamma = Company("Gamma", 80, -5, 40)

    fund = Portfolio("Derek Capital")
    fund.add_company(acme)
    fund.add_company(beta)
    fund.add_company(gamma)

    print(fund.total_revenue())       
    print(fund.risky_companies())     
    fund.print_report()