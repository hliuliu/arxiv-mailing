


import parser as _parser
import entry as _entry
import os
import categories as _categories
from to_dict_support import DictionaryConverter

class Collection(DictionaryConverter):

	_instances = set()

	def __init__(self, parser, limit=None):
		if not isinstance(parser, _parser.Parser):
			raise TypeError('Argument "parser" must be an instance of parser.Parser')
		if limit is None: 
			self._entries = [entry for entry in parser]
		else:
			self._entries = []
			for entry in parser:
				if len(self._entries)>=limit:
					break
				self._entries.append(entry)
		self._inst_num = len(Collection._instances)
		self._dict = None
		Collection._instances.add(self)

	def __iter__(self):
		return iter(self._entries)

	def __len__(self):
		return len(self._entries)

	@staticmethod
	def empty_collection():
		return Collection(_parser.Parser())

	@staticmethod
	def all():
		p = _parser.Parser()
		p.feed_all()
		return Collection(p)


	@staticmethod
	def concat(*colls):
		entries = []
		for c in colls:
			entries.extend(c._entries)
		res = Collection.empty_collection()
		res._entries.extend(entries)
		return res


	def filter(self, criteria, negate=False):
		coll = Collection.empty_collection()
		orig_criteria = criteria
		if negate:
			criteria = lambda e: not orig_criteria(e)
		coll._entries = [entry for entry in self if criteria(entry)]
		return coll

	def filter_by_category(self, categories, negate = False):
		if isinstance(categories, _categories.Category):
			categories = [categories]
		return self.filter((lambda entry: any([(c in entry.category_list) for c in categories])), negate)

	def duplicate(self):
		dup = Collection.empty_collection()
		dup._entries = list(self._entries)
		return dup

	def truncate(self, num_entries):
		dup = self.duplicate()
		dup._entries = dup._entries[:num_entries]
		return dup

	def reverse(self):
		dup = self.duplicate()
		dup._entries.reverse()
		return dup


	def sorted_by(self, key, reverse=False):
		dup = self.duplicate()
		dup._entries.sort(key=key, reverse=reverse)
		return dup

	def sorted_by_date(self, reverse=True):
		return self.sorted_by(lambda e: e.date,reverse)


	def to_markdown(self, save=True, filename=None, directory=None):
		output = '\n\n\n'.join(
			[entry.to_markdown(save=False) for entry in self]
		)

		if save:
			if filename is None:
				filename = f'collection_{self._inst_num}.md'
			if directory is None:
				directory = os.curdir
			filename = os.path.join(directory, filename)
			os.makedirs(os.path.split(filename)[0], exist_ok=True)
			with open(filename, 'w') as f:
				f.write(output)
				f.write('\n')
		return output

	### for dicts ###

	def _asdict(self):
		if self._dict is None:
			self._dict = {entry.arxiv_id:[] for entry in self}
			for entry in self:
				self._dict[entry.arxiv_id].append(dict(entry))
		return self._dict

	### end for dicts ###




