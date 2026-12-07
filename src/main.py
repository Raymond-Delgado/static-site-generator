import sys
from gencontent import *


def main():
  if len(sys.argv) >= 2:
    basepath = sys.argv[1]
  else:
    basepath = '/'
  print (basepath)
  #test = TextNode('test text', 'bold')
  #print(test)
  copy_source_content('./static', './docs')
  #generate_page ('./content/index.md', 'template.html', './public/index.html')
  #generate_page('./content/blog/glorfindel/index.md', 'template.html', './public/blog/glorfindel/index.html')
  #generate_page('./content/blog/tom/index.md','template.html','./public/blog/tom/index.html')
  #generate_page('./content/blog/majesty/index.md','template.html','./public/blog/majesty/index.html')
  #generate_page('./content/contact/index.md','template.html','./public/contact/index.html')
  generate_page_pecursively('./content', 'template.html', './docs', basepath)
 
main()