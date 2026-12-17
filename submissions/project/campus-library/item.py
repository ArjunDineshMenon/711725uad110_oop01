# item.py
from abc import ABC, abstractmethod


class Item(ABC):
	def __init__(self, title, author):
		self.title = title
		self.author = author
		self._available = True

	@abstractmethod
	def describe(self):
		...

	@abstractmethod
	def loan_days(self):
		...

	def borrow(self):
		if not self._available:
			return False
		self._available = False
		return True

	def __str__(self):
		return self.describe()

	def __eq__(self, other):
		if not isinstance(other, Item):
			return NotImplemented
		if type(self) is not type(other):
			return False
		return (self.title, self.author) == (other.title, other.author)