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

acme = Company("Acme", 100, 25, 50)
beta = Company("Beta", 250, 30, 120)
gamma = Company("Gamma", 80, -5, 40)
directory = {"Acme": acme, "Beta": beta, "Gamma": gamma}

print(directory["Gamma"].debt)
print(directory["Beta"].margin())