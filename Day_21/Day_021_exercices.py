import math
from collections import Counter


# Exercice Level 1 :

class Statistics:
    def __init__(self, data):
        self.data = list(data)

    def count(self):
        return len(self.data)

    def sum(self):
        return sum(self.data)

    def min(self):
        return min(self.data)

    def max(self):
        return max(self.data)

    def range(self):
        return self.max() - self.min()

    def mean(self):
        return round(self.sum() / self.count())

    def median(self):
        values = sorted(self.data)
        middle = self.count() // 2
        if self.count() % 2 == 1:
            return values[middle]
        return (values[middle - 1] + values[middle]) / 2

    def mode(self):
        value, count = Counter(self.data).most_common(1)[0]
        return {'mode': value, 'count': count}

    def _variance(self):
        mean = self.sum() / self.count()
        return sum((x - mean) ** 2 for x in self.data) / self.count()

    def var(self):
        return round(self._variance(), 1)

    def std(self):
        return round(math.sqrt(self._variance()), 1)

    def percentile(self, p):
        values = sorted(self.data)
        index = (len(values) - 1) * p / 100
        lower, upper = math.floor(index), math.ceil(index)
        return values[lower] + (values[upper] - values[lower]) * (index - lower)

    def freq_dist(self):
        counts = Counter(self.data)
        return sorted(((count / self.count() * 100, value) for value, count in counts.items()),
                      reverse=True)

    def describe(self):
        mode = self.mode()
        return '\n'.join([
            f'Count: {self.count()}',
            f'Sum:  {self.sum()}',
            f'Min:  {self.min()}',
            f'Max:  {self.max()}',
            f'Range:  {self.range()}',
            f'Mean:  {self.mean()}',
            f'Median:  {self.median()}',
            f"Mode:  ({mode['mode']}, {mode['count']})",
            f'Variance:  {self.var()}',
            f'Standard Deviation:  {self.std()}',
            f'Frequency Distribution: {self.freq_dist()}',
        ])


ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]
data = Statistics(ages)
print('Count:', data.count())
print('Sum: ', data.sum())
print('Min: ', data.min())
print('Max: ', data.max())
print('Range: ', data.range())
print('Mean: ', data.mean())
print('Median: ', data.median())
print('Mode: ', data.mode())
print('Standard Deviation: ', data.std())
print('Variance: ', data.var())
print('Percentile 25: ', data.percentile(25))
print('Frequency Distribution: ', data.freq_dist())
print(data.describe())


# Exercice Level 2 :

class PersonAccount:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = []
        self.expenses = []

    def add_income(self, amount, description):
        self.incomes.append((amount, description))

    def add_expense(self, amount, description):
        self.expenses.append((amount, description))

    def total_income(self):
        return sum(amount for amount, _ in self.incomes)

    def total_expense(self):
        return sum(amount for amount, _ in self.expenses)

    def account_balance(self):
        return self.total_income() - self.total_expense()

    def account_info(self):
        lines = [f'{self.firstname} {self.lastname}', 'Incomes:']
        lines += [f'  + {amount} {description}' for amount, description in self.incomes]
        lines.append('Expenses:')
        lines += [f'  - {amount} {description}' for amount, description in self.expenses]
        lines.append(f'Balance: {self.account_balance()}')
        return '\n'.join(lines)


account = PersonAccount('Asabeneh', 'Yetayeh')
account.add_income(3000, 'Salary')
account.add_income(500, 'Freelance')
account.add_expense(900, 'Rent')
account.add_expense(250, 'Food')
print(account.total_income())
print(account.total_expense())
print(account.account_balance())
print(account.account_info())
