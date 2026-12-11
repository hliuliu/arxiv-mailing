

from parser import Parser
import os


p = Parser()
p.feed_all()

for entry in p:
	entry.to_markdown(directory=os.path.join('all_markdowns', entry.arxiv_id))




