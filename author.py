



class Author(object):

	_instances = {}

	def __new__(cls, name):
		if name in cls._instances:
			return cls._instances[name]
		self = super().__new__(cls)
		self._name = name
		self._publications = {} # arxiv link: arxiv entry
		cls._instances[name] = self
		return self


	def publications(self):
		for pub in self._publications.values():
			yield pub


	def add_publication(self, pub):
		# pub is an arxiv entry
		if self.has_publication(pub):
			raise IndexError(f'Duplicate ArXiV ID: {pub.arxiv_id}')
		self._publications[pub.arxiv_id] = pub
		

	def has_publication(self, pub):
		# pub is an arxiv entry
		return pub.arxiv_id in self._publications














