



class Author(object):

	_instances = {}

	def __new__(cls, name):
		if name in cls._instances:
			return cls._instances[name]
		self = super().__new__(cls)
		self._name = name
		self._publications = {} # arxiv id: arxiv entry
		cls._instances[name] = self
		return self


	def publications(self):
		for pub in self._publications.values():
			yield pub

	@property
	def fullname(self):
		return self._name
	
	def __str__(self):
		return self.fullname

	def __repr__(self):
		return f'{type(self).__name__}("{self}")'


	def add_publication(self, pub):
		# pub is an arxiv entry
		if self.has_publication(pub):
			if pub is not self._publications[pub.arxiv_id]:
				raise IndexError(f'Duplicate ArXiV ID: {pub.arxiv_id}')
		self._publications[pub.arxiv_id] = pub


	def has_publication(self, pub):
		# pub is an arxiv entry
		return pub.arxiv_id in self._publications





class AuthorList(object):

	_transform_to_author = lambda a : a if isinstance(a, Author) else Author(a)

	@staticmethod
	def all_existing_authors():
		return AuthorList(list(Author._instances.values()))

	def __init__(self, authors):
		self._authors = list(map(AuthorList._transform_to_author,authors))
		

	def __iter__(self):
		for a in self._authors:
			yield a

	def __str__(self):
		return ', '.join(map(str,self))

	def __len__(self):
		return len(self._authors)

	def publications(self):
		self._combined_publications = {}
		for a in self._authors:
			for p in a.publications():
				self._combined_publications[p.arxiv_id] = p
		# combined publications of all authors in the list
		for pub in self._combined_publications.values():
			yield pub

	def sorted_by_fullname(self):
		L = list(self)
		L.sort(key=lambda a: a.fullname)
		return AuthorList(L)


	def search(self, substr, case_sensitive=False):
		return AuthorList([a for a in self._authors if ((substr in a.fullname) if case_sensitive else (substr.lower() in a.fullname.lower()) )])








