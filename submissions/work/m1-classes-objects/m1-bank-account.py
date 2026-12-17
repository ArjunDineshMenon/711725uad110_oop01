class BankAccount:
	def __init__(self, owner, balance=0):
		self.owner = owner
		self.balance = balance

	def deposit(self, amount):
		if amount <= 0:
			raise ValueError("Deposit amount must be positive")
		self.balance += amount
		return self.balance

	def withdraw(self, amount):
		if amount <= 0:
			raise ValueError("Withdrawal amount must be positive")
		if amount > self.balance:
			return False
		self.balance -= amount
		return True

	def statement(self):
		return f"{self.owner}: {self.balance}"


acc = BankAccount("Asha")
acc.deposit(200)
print(acc.withdraw(50))
print(acc.withdraw(500))
print(acc.statement())