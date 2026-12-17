

from parser import Parser
from collection import Collection
import os


p = Parser()
dt=p.feed_most_recent()
Collection(p).to_markdown(filename=f'{dt.month}-{dt.day}-{dt.year}.md')

# used = set()

# for entry in p:
# 	if entry.arxiv_id in used:
# 		continue
# 	entry.to_markdown(directory=os.path.join('most_recent_markdowns', entry.arxiv_id))
# 	used.add(entry.arxiv_id)
# 	print(entry.arxiv_id)
# 	print(entry.abstract)







