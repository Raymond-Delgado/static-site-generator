import re
from enum import Enum
from htmlnode import HTMLNode, ParentNode
from textnode_methods import *
from textnode import TextNode

class BlockType(Enum):
  PARAGRAPH = 'paragraph'
  HEADING = 'heading'
  CODE = 'code'
  QUOTE = 'quote'
  UNORDEREDLIST = 'unordered_list'
  ORDEREDLIST = 'ordered_list'

def markdown_to_blocks(markdown: str) -> list[str]:
  temp_list = markdown.split('\n\n')
  master_list = []
  for text in temp_list:
    if text:
      master_list.append(text.strip())
  return master_list

def block_to_block_type(markdown_block: str) -> BlockType:
  if markdown_block.startswith((
    '# ', '## ', '### '
    ,'#### ', '##### ', '###### '
  )):
    return BlockType.HEADING
  if markdown_block.startswith('```\n') and markdown_block.endswith('```'):
    return BlockType.CODE
  quote_block = True
  unordered_list_block = True
  ordered_list_block = True
  ol_line_num = 1
  lines = markdown_block.split('\n')
  for line in lines:
    still_searching = quote_block or unordered_list_block or ordered_list_block
    if line[0] != '>':
      quote_block = False
    if not line.startswith('- '):
      unordered_list_block = False
    if not line.startswith(f'{ol_line_num}. '):
      ordered_list_block = False
    if not still_searching:
      break
    ol_line_num += 1

  if quote_block:
    return BlockType.QUOTE
  if unordered_list_block:
    return BlockType.UNORDEREDLIST
  if ordered_list_block:
    return BlockType.ORDEREDLIST
  return BlockType.PARAGRAPH

def text_to_children(text: str) -> list[HTMLNode]:
  text_nodes = text_to_textnodes(text)
  children_list = []
  for text_node in text_nodes:
    html_node = text_node_to_html_node(text_node)
    children_list.append(html_node)
  return children_list

def markdown_to_html_node(markdown) -> ParentNode:
  main_list = []
  markdown_blocks = markdown_to_blocks(markdown)
  for block in markdown_blocks:
    block_type = block_to_block_type(block)
    lines = block.split('\n')
    new_lines = []
    match block_type:
      case BlockType.PARAGRAPH:
        block_node = ParentNode('p', None)
        block = block.replace("\n", " ")
      case BlockType.HEADING:
        heading_level = block.count("#")
        block_node = ParentNode(f'h{heading_level}', None)
        heading_str = '#' * heading_level
        for line in lines:
           new_lines.append(line.removeprefix(heading_str + ' '))
        block = '\n'.join(new_lines)
      case BlockType.CODE:
        block = block.removeprefix("```\n")
        block = block.removesuffix('```')
        code_txt_node = TextNode(block, TextType.CODE)
        code_html_node = text_node_to_html_node(code_txt_node)
        block_node = ParentNode('pre', [code_html_node])
        main_list.append(block_node)
        continue
      case BlockType.QUOTE:
        block_node = ParentNode('blockquote', None)
        for line in lines:
          new_lines.append(line.removeprefix('>').strip())
        block = '\n'.join(new_lines)
      case BlockType.UNORDEREDLIST:
        block_node = ParentNode('ul', None)
        for line in lines:
          line_node = ParentNode('li', None)
          line_node_children = text_to_children(line.removeprefix('- '))
          line_node.children = line_node_children
          new_lines.append(line_node)
        block_node.children = new_lines
        main_list.append(block_node)
        continue
      case BlockType.ORDEREDLIST:
        block_node = ParentNode('ol', None)
        for line in lines:
          line_node = ParentNode('li', None)
          line_node_children = text_to_children(line[3:])
          line_node.children = line_node_children
          new_lines.append(line_node)
        block_node.children = new_lines
        main_list.append(block_node)
        continue
    node_children = text_to_children(block)
    block_node.children = node_children
    main_list.append(block_node)
  return ParentNode('div', main_list)


# CH5: WEBPAGE - L2: GNERATE PAGE 
# Step 01: Create a function to return the h1 header from the markdown file.
# Raise an exception if no h1 header is found
def extract_title(markdown):
  lines = markdown.split('\n')  
  for line in lines:
    if line.startswith('# '):
      clean_line = line.removeprefix('# ')
      return clean_line.strip()
  raise Exception('ERROR - NO VALID TITLE PROVIDED - PLEASE INDICATE TITLE WITH \'# \'')