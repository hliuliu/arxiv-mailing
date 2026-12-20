


import parser as _parser
import entry as _entry
import os
import categories as _categories

class Collection(object):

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
		Collection._instances.add(self)

	def __iter__(self):
		return iter(self._entries)

	def __len__(self):
		return len(self._entries)

	@staticmethod
	def empty_collection():
		return Collection(_parser.Parser())


	def filter(self, criteria):
		coll = Collection.empty_collection()
		coll._entries = [entry for entry in self if criteria(entry)]
		return coll

	def filter_by_category(self, categories):
		if isinstance(categories, _categories.Category):
			categories = [categories]
		return self.filter(lambda entry: any([(c in entry.category_list) for c in categories]))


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

