from gencontent import *

def main():
  #test = TextNode('test text', 'bold')
  #print(test)
  copy_source_content('./static', './public')
  #generate_page ('./content/index.md', 'template.html', './public/index.html')
  #generate_page('./content/blog/glorfindel/index.md', 'template.html', './public/blog/glorfindel/index.html')
  #generate_page('./content/blog/tom/index.md','template.html','./public/blog/tom/index.html')
  #generate_page('./content/blog/majesty/index.md','template.html','./public/blog/majesty/index.html')
  #generate_page('./content/contact/index.md','template.html','./public/contact/index.html')
  generate_page_pecursively('./content', 'template.html', './public')
 
main()