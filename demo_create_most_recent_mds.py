

from parser import Parser
import os


p = Parser()
p.feed_most_recent()

used = set()

for entry in p:
	if entry.arxiv_id in used:
		continue
	entry.to_markdown(directory=os.path.join('most_recent_markdowns', entry.arxiv_id))
	used.add(entry.arxiv_id)
	print(entry.arxiv_id)
	print(entry.abstract)




