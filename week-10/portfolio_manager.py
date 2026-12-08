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
        self.directory = {}

    def add_company(self, company):
        self.companies.append(company)
        self.directory[company.name] = company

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

    def highest_ebitda(self):
        if len(self.companies) == 0:
            return None
        champion = self.companies[0]
        for c in self.companies[1:]:
            if c.ebitda > champion.ebitda:
                champion = c
        return champion

    def sort_by_revenue(self):
        items = self.companies[:]
        for i in range(1, len(items)):
            j = i
            while j > 0 and items[j].revenue > items[j-1].revenue:
                items[j], items[j-1] = items[j-1], items[j]
                j -= 1
        return items

    def find(self, name):
        return self.directory.get(name)
    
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

    best = fund.highest_ebitda()
    print(best.name, best.ebitda)    

    empty = Portfolio("Empty Fund")
    print(empty.highest_ebitda())    

    ranking = fund.sort_by_revenue()
    for c in ranking:
        print(c.name, c.revenue)

    result = fund.find("Beta")
    print(result.name, result.revenue)     # Beta 250

    print(fund.find("Tesla"))              # None
