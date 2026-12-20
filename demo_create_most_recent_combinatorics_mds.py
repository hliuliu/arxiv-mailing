

from parser import Parser
from collection import Collection
from categories import math
import os


p = Parser()
dt=p.feed_most_recent()
Collection(p).filter_by_category(math.CO).to_markdown(filename=f'{dt.month}-{dt.day}-{dt.year}-math-CO-only.md')

# used = set()

# for entry in p:
# 	if entry.arxiv_id in used:
# 		continue
# 	entry.to_markdown(directory=os.path.join('most_recent_markdowns', entry.arxiv_id))
# 	used.add(entry.arxiv_id)
# 	print(entry.arxiv_id)
# 	print(entry.abstract)







