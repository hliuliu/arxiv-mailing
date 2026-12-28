


from abc import ABC, abstractmethod
import json


class DictionaryConverter(ABC):

	@abstractmethod
	def _asdict(self):
		pass


	def keys(self):
		return self._asdict().keys()


	def __getitem__(self, key):
		return self._asdict()[key]

	def json(self, file_handle=None):
		if file_handle is None:
			return json.dumps(dict(self))
		json.dump(dict(self), file_handle)




