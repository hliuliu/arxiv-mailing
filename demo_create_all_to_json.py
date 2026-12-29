



from parser import Parser
import os,json
from collections import defaultdict
from collection import Collection
from datetime import datetime


# p = Parser()
# p.feed_all()

# data = defaultdict(list)

# for entry in p:
# 	data[entry.arxiv_id].append(
# 		dict(
# 			title = entry.title,
# 			replaced = entry.is_replaced,
# 			authors = [a.fullname for a in entry.authors()],
# 			date = datetime.strftime(entry.date, '%a, %d %b %Y %H:%M:%S'),
# 			comments = entry.comment,
# 			categories = [c.category_id() for c in entry.category_list],
# 			abstract = entry.abstract,
# 			cross_listed = entry.is_cross_listed
# 		)
# 	)


# for key, value in data.items():
# 	if len(value)>1:
# 		print(f'{key}:{json.dumps(value)}')
# 		input()


coll = Collection.all()

data = dict(coll)


with open('all_entries.json', 'w', encoding='utf-8') as f:
	json.dump(data, f, indent = 4)

