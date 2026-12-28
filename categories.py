

from enum import Enum



class Category(object):
	_instances = {}

	def __new__(cls, subject, cat_id='', cat_name=None, desc=None):
		key = (subject, cat_id)
		if key in cls._instances:
			return cls._instances[key]
		self = super().__new__(cls)
		self._subject = subject
		self._cat_id = cat_id
		self._cat_name = cat_name
		self._description = desc
		Category._instances[key] = self
		return self

	@property
	def subject(self):
		return self._subject


	@property
	def description(self):
		return self._description


	def category_id(self, incl_subject=True):
		return f'{self._subject}.{self._cat_id}' if incl_subject else self._cat_id

	def __repr__(self):
		return f'{type(self).__name__}({repr(self.subject)},{repr(self.category_id(False))})'

	@property
	def name(self):
		return self._cat_name

	@staticmethod
	def existing_categories():
		return list(Category._instances.values())



	def __str__(self):
		return f"{self.category_id()}{f' ({self.name})' if self.name is not None else ''}: {'[no description]' if self.description is None else self.description}"
	
	

class math(object):
	_mk_category = lambda cid, cname=None, desc=None: Category('math', cid, cname, desc)
	_metadata = dict(
		AG = dict(
			cname = 'Algebraic Geometry', 
			desc = None
		),
		CO = dict(
			cname = 'Combinatorics', 
			desc = 'Discrete mathematics, graph theory, enumeration, combinatorial optimization, Ramsey theory, combinatorial game theory'
		),
		GR = dict(
			cname = 'Group Theory', 
			desc = None
		),
		NT = dict(
			cname = 'Number Theory', 
			desc = None
		),
		RA = dict(
			cname = 'Rings and Algebras', 
			desc = None
		),
		RT = dict(
			cname = 'Representation Theory', 
			desc = None
		),
	)
	
	
		
for key, value in math._metadata.items():
	setattr(math, key, math._mk_category(key, value['cname'], value['desc']))



