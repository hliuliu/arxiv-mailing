


import re,os
from datetime import datetime
import author as _author
import categories as _cat
from to_dict_support import DictionaryConverter


class Entry(DictionaryConverter):

	def __init__(self, content):
		self._raw_content = content
		self._partition()
		if len(self._partitioned_content)>=3:
			m = re.search(
				r'\(\s*(https.*?)\s*,\s*(.*)\)', 
				self._partitioned_content[-1]
				)
			if m:
				self._link, self._filesize = m.groups()
			else:
				raise Error('Invalid Content Format')
			self._preamble = self._partitioned_content[1]
			self._preamble =self._aggregate_lines(self._preamble)
			self._parse_preamble()
			if len(self._partitioned_content)>3:
				self._abstract = ' '.join(self._partitioned_content[3])
			else:
				self._abstract = None
		else:
			raise Error('Invalid Content Format')
		self._dict = None


	def __str__(self):
		return f'{self._arxiv_id}: {self.title}'

	def arxiv_output(self):
		return '\n'.join(self._raw_content)


	@property
	def abstract(self):
		return self._abstract

	@property
	def link(self):
		return self._link

	@property
	def title(self):
		return self._title
	

	@property
	def comment(self):
		return self._comment

	@property
	def arxiv_id(self):
		return self._arxiv_id

	@property
	def date(self):
		return self._date

	@property
	def is_cross_listed(self):
		return self._is_cross_listed

	@property
	def is_replaced(self):
		return self._is_replaced


	def authors(self):
		return self._author_list
	
	
	@property
	def category_list(self):
		return list(self._category_list)
	

	def filesize(self, include_units=False):
		m = re.search(r'^(\d+)(.*)$', self._filesize)
		num = int(m.group(1))
		return (num,m.group(2)) if include_units else num

	@staticmethod
	def _parse_authors(authors):
		#TODO: create an author class and use it
		author_list = []
		for token in authors.split(','):
			token = token.strip()
			for person in token.split(' and '):
				person = person.strip()
				if person.startswith('and '):
					person = person[4:]
				if person.endswith(' and'):
					person = person[:-4]
				author_list.append(person.strip())
		return _author.AuthorList(author_list) 

	@staticmethod
	def _parse_categories(categories):
		return list(map(lambda args: _cat.Category(*(args.split('.'))), categories.split())) # do nothing for now

	@staticmethod
	def _parse_MSC_classes(MSC_classes):
		#TODO
		return MSC_classes # do nothing for now

	@staticmethod
	def _aggregate_lines(lines):
		agglines = []
		for L in lines:
			if re.search(r'^\s+(.*)$', L) and agglines:
				agglines[-1]+=' '+L.strip()
			else:
				agglines.append(L.strip())
		return agglines


	def to_markdown(self, save=True, filename=None, directory=None):
		output = f"""
## {self.title}
#### arXiv:[{self.arxiv_id}]({self.link}) 

###### Authors: {', '.join(map(str,self.authors()))}

###### Date: {datetime.strftime(self.date, '%a, %d %b %Y %H:%M:%S')}

**Categories:** 
* {'\n* '.join(map((lambda c: c.category_id() if c.name is None else f'{c.category_id()} ({c.name})'),self._category_list))}

<details>
<summary>Abstract</summary>
{(lambda x: '' if x is None else x)(self.abstract)}
</details>
"""
		if save:
			if filename is None:
				filename = f'{self.arxiv_id}.md'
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
		entry = self
		if self._dict is None:
			self._dict = dict(
				title = entry.title,
				replaced = entry.is_replaced,
				authors = [a.fullname for a in entry.authors()],
				date = datetime.strftime(entry.date, '%a, %d %b %Y %H:%M:%S'),
				comments = entry.comment,
				categories = [c.category_id() for c in entry.category_list],
				abstract = entry.abstract,
				cross_listed = entry.is_cross_listed,
				arxiv_id = entry.arxiv_id,
				link = entry.link
			)
		return self._dict

	### end for dicts ###




	def _parse_preamble(self):
		self._title = None
		self._comment = ''
		self._arxiv_id = None
		self._date = None
		self._is_replaced = False
		self._is_cross_listed = False
		self._MSC_classes = None
		commentlines = []
		readingcomment = False
		for line in self._preamble:
			if readingcomment:
				m = re.search(r'^\s+(.*)$', line)
				if m:
					commentlines.append(line.strip())
					continue
				else:
					readingcomment = False
			if line.strip().startswith('replaced'):
				self._is_replaced = True
				m = re.search(r'^replaced\s+with\s+revised\s+version\s+(.*)\s+\(.*\)\s*$', line)
				if m:
					self._date = m.group(1).strip()
					self._date = datetime.strptime(self._date.strip(), '%a, %d %b %Y %H:%M:%S %Z')
				continue
			if ':' in line:
				key, value = re.split(r':\s*', line, maxsplit=1)
				key = key.strip().lower()
				if key=='title':
					self._title = value.strip()
				if key=='comments':
					readingcomment = True
					commentlines.append(value.strip())
				if key=='authors':
					self._author_list = self._parse_authors(value)
					for a in self._author_list:
						try:
							a.add_publication(self)
						except:
							pass
				if key=='categories':
					self._category_list = self._parse_categories(value)
				if key=='arxiv' and self._arxiv_id is None:
					# handle cross-listings
					m = re.search(r'^(.*?)\s*\(\*(.*)\*\)$',value.strip())
					if m:
						value = m.group(1)
						if m.group(2)=='cross-listing':
							self._is_cross_listed = True
					self._arxiv_id = value
				if key=='date':
					self._date = value
					self._date = re.search(r'^(.*)\(.*\).*$', self._date).group(1)
					self._date = datetime.strptime(self._date.strip(), '%a, %d %b %Y %H:%M:%S %Z')
				if key=='msc-class':
					self._MSC_classes = self._parse_MSC_classes(value.strip())
		self._comment = ' '.join(commentlines)
		


	def _partition(self):
		self._partitioned_content = []
		block = []
		for line in self._raw_content:
			if re.search(r'^\\\\', line):
				if block: 
					self._partitioned_content.append(block)
				block = []
				self._partitioned_content.append(line)
			else:
				block.append(line)





