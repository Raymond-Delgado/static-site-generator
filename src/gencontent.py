# import statments
import os
import shutil
from markdown_blocks import extract_title, markdown_to_html_node
from htmlnode import ParentNode

def copy_source_content(source: str, destination: str):
  content = os.listdir(source)
  if not os.path.isdir(destination):
    os.mkdir(destination)
  for item in content:
      item_path = os.path.join(source, item)
      goal_path = os.path.join(destination, item)
      if os.path.isfile(item_path):
        #print(item)
        #print(goal_path)
        shutil.copy(item_path, destination)
      elif os.path.isdir(item_path):
        goal_path = os.path.join(destination, item)
        copy_source_content(item_path, goal_path)

def generate_page (from_path: str, template_path: str, dest_path: str, prefix: str):
  print(prefix)
  #print(f'Generating page from {from_path} to {dest_path} using {template_path}')
  
  with open(from_path, 'r') as f:
    raw_md = f.read()
  #print(raw_md)

  with open(template_path, 'r') as f:
    template_html = f.read()
  #print(template_html)

  page_content = markdown_to_html_node(raw_md)
  #print(f'PAGE CONTENT: {page_content.to_html()}')
  page_title = extract_title(raw_md)
  #print(f'PAGE TITLE: {page_title}')

  new_html = template_html.replace('{{ Title }}', page_title).replace('{{ Content }}', page_content.to_html())
  final_html = new_html.replace('href="/', f'href="{prefix}').replace('src="/',f'src="{prefix}')
  #print(final_html)

  dest_dir = os.path.dirname(dest_path)
  if dest_dir:
   os.makedirs(dest_dir, exist_ok = True)
  with open(dest_path, 'w') as f:
    print(final_html[:400])
    print(os.path.abspath(dest_path))
    f.write(final_html)

def generate_page_pecursively(from_dir: str, template_path: str, dest_dir: str, prefix: str): 
  content = os.listdir(from_dir)
  for item in content:
    item_path = os.path.join(from_dir, item)
    goal_path = os.path.join(dest_dir, item)
    if os.path.isfile(item_path) and item_path.endswith('.md'):
      goal_path = goal_path.removesuffix('.md')+'.html'
      generate_page (item_path, template_path, goal_path, prefix)
    elif os.path.isdir(item_path):
      generate_page_pecursively(item_path, template_path, goal_path, prefix)