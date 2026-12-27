


from abc import ABC, abstractmethod



class DictionaryConverter(ABC):

	@abstractmethod
	def _asdict(self):
		pass


	def keys(self):
		return self._asdict().keys()


	def __getitem__(self, key):
		return self._asdict()[key]



