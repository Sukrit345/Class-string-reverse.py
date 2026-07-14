class reverse:

	def __init__(self,string_name):
		self.strname = string_name
		self.rev = self.reversed()


	def reversed(self):
		rev = self.strname[::-1]
		self.reverse = rev

	def display(self):
		print(self.rev)

str = reverse('hello')
str.display()