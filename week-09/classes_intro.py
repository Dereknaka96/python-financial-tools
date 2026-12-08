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


acme = Company("Acme", 100, 25, 50)
beta = Company("Beta", 250, 30, 120)
gamma = Company("Gamma", 80, -5, 40)

print(acme.margin())
print(acme.debt_ebitda())
print(gamma.debt_ebitda())