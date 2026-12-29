

import sys
from collection import Collection


DEBUG = len(sys.argv)>1 and sys.argv[1].lower().strip()=='debug'




def main():
	print('# Getting Started')
	print()
	print('## Summary Statistics')
	print()
	coll = Collection.all()
	print(f'#### Total number of ArXiv entries (including replaced submissions): {len(coll)}')


if DEBUG:
	main()
else:
	with open('README.md', 'w') as sys.stdout:
		main()










