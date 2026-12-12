




class Category(object):
	_instances = {}

	def __new__(cls, subject, cat_id, cat_name=None, desc=None):
		key = (subject, cat_id)
		if key in cls._instances:
			return cls._instances[key]
		self = super().__new__(cls)
		#TODO
		Category._instances[key] = self
	
		



