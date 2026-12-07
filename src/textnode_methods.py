import re
from textnode import TextNode, TextType
from htmlnode import LeafNode

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
  match text_node.text_type:
    case TextType.TEXT:
      return LeafNode(None, text_node.text, None)
    case TextType.BOLD:
      return LeafNode('b', text_node.text, None)
    case TextType.ITALIC:
      return LeafNode('i', text_node.text, None)
    case TextType.CODE:
      return LeafNode('code', text_node.text, None)
    case TextType.LINK:
      return LeafNode('a',text_node.text,{'href':text_node.url})
    case TextType.IMAGE:
      return LeafNode('img','',{'src':text_node.url, 'alt':text_node.text})
    case _:
      raise Exception('ERROR - PLEASE PROVIDE A VALID TEXT TYPE!!!')

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
  new_list = []

  for old_node in old_nodes:
    if old_node.text_type != TextType.TEXT:
      new_list.append(old_node)
    else:
      temp_list = old_node.text.split(delimiter)
      if len(temp_list) % 2 == 0:
        raise ValueError(f'ERROR - INVALID MARKDOWN SYNTAX: {old_node.text} does not have a valid closing')
      for index, text in enumerate(temp_list):
        if not text:
          continue
        if index % 2 == 0:
          new_list.append(TextNode(text, TextType.TEXT))
        else:
          new_list.append(TextNode(text, text_type))     
  return new_list

def extract_markdown_images(text):
  regex_image = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
  matches = re.findall(regex_image, text)
  return matches

def extract_markdown_links(text):
  regex_link = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
  matches = re.findall(regex_link, text)
  return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
  new_list = []

  for old_node in old_nodes:
      node_imgs = extract_markdown_images(old_node.text)
      remaining = old_node.text
      if not node_imgs:
        new_list.append(old_node)
        continue

      for node_img in node_imgs:
        marker = f'![{node_img[0]}]({node_img[1]})'
        parts = remaining.split(marker, 1)
        if parts[0]:
          new_list.append(TextNode(parts[0], TextType.TEXT))
        new_list.append(TextNode(node_img[0], TextType.IMAGE, node_img[1]))
        remaining = parts[1]
      if remaining:
        new_list.append(TextNode(remaining, TextType.TEXT))
  return new_list
                  
def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
  new_list = []

  for old_node in old_nodes:
      node_links = extract_markdown_links(old_node.text)
      remaining = old_node.text
      if not node_links:
        new_list.append(old_node)
        continue

      for node_link in node_links:
        marker = f'[{node_link[0]}]({node_link[1]})'
        parts = remaining.split(marker, 1)
        if parts[0]:
          new_list.append(TextNode(parts[0], TextType.TEXT))
        new_list.append(TextNode(node_link[0], TextType.LINK, node_link[1]))
        remaining = parts[1]
      if remaining:
        new_list.append(TextNode(remaining, TextType.TEXT))
  return new_list

def text_to_textnodes(text: str) -> list[TextNode]:
  master_list = TextNode(text, TextType.TEXT)
  master_list = split_nodes_delimiter([master_list], '**', TextType.BOLD)
  master_list = split_nodes_delimiter(master_list,'_',TextType.ITALIC)
  master_list = split_nodes_delimiter(master_list, '`', TextType.CODE)
  master_list = split_nodes_image(master_list)
  master_list = split_nodes_link(master_list)
  return master_list 