import unittest
from markdown_blocks import *

class TestMarkdownBlock(unittest.TestCase):
  def test_markdown_to_blocks(self):
    md = """
  This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
    blocks = markdown_to_blocks(md)
    self.assertEqual(blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
      )
  def test_markdown_to_blocks_v2(self):
    md = """
This is **bolded** paragraph



- This is a list
- with items
"""
    blocks = markdown_to_blocks(md)
    self.assertEqual(blocks,
            [
                "This is **bolded** paragraph",
                "- This is a list\n- with items",
            ],
      )

  def test_block_to_heading(self):
    heading_one = '# Heading'
    answer = block_to_block_type(heading_one)
    self.assertEqual(answer, BlockType.HEADING)
    heading_two = '## Heading'
    answer = block_to_block_type(heading_two)
    self.assertEqual(answer, BlockType.HEADING)
    heading_three = '### Heading'
    answer = block_to_block_type(heading_three)
    self.assertEqual(answer, BlockType.HEADING)
    heading_four = '#### Heading'
    answer = block_to_block_type(heading_four)
    self.assertEqual(answer, BlockType.HEADING)
    heading_five = '##### Heading'
    answer = block_to_block_type(heading_five)
    self.assertEqual(answer, BlockType.HEADING)
    heading_six = '###### Heading'
    answer = block_to_block_type(heading_six)
    self.assertEqual(answer, BlockType.HEADING)
    heading_false = '##Heading'
    answer = block_to_block_type(heading_false)
    self.assertNotEqual(answer, BlockType.HEADING)
  
  def test_block_to_code(self):
    code_block_valid = '```\nCode```'
    answer = block_to_block_type(code_block_valid)
    self.assertEqual(answer, BlockType.CODE)
    code_block_invalid = '```Code```'
    answer = block_to_block_type(code_block_invalid)
    self.assertNotEqual(answer, BlockType.CODE)
  
  def test_block_to_quote(self):
    quote_block_valid = '>Qoute 1\n> Quote 2\n>Quote 3'
    answer = block_to_block_type(quote_block_valid)
    self.assertEqual(answer, BlockType.QUOTE)
    quote_block_invalid = '>Quote 1\nQuote 3\n>Quote 4'
    answer = block_to_block_type(quote_block_invalid)
    self.assertNotEqual(answer, BlockType.QUOTE)
  
  def test_block_to_unordered(self):
    unordered_block_valid = '- line item 1\n- line item 2\n- line item 3'
    answer = block_to_block_type(unordered_block_valid)
    self.assertEqual(answer, BlockType.UNORDEREDLIST)
    unordered_block_invalid = '-line item 1\n- line item 2\n- line item 3'
    answer = block_to_block_type(unordered_block_invalid)
    self.assertNotEqual(answer, BlockType.UNORDEREDLIST)
  
  def test_block_to_ordered(self):
    ordered_block_valid = '1. Line Item 1\n2. Line Item 2\n3. Line Item 3'
    answer = block_to_block_type(ordered_block_valid)
    self.assertEqual(answer, BlockType.ORDEREDLIST)
    ordered_block_invalid = '1. Line Item 1\n1. Line Item 2\n2. Line Item 3'
    answer = block_to_block_type(ordered_block_invalid)
    self.assertNotEqual(answer, BlockType.ORDEREDLIST)
  
  def test_default(self):
    paragraph_block_valid = '1. Line Item 1\n1. Line Item 2\n2. Line Item 3'
    answer = block_to_block_type(paragraph_block_valid)
    self.assertEqual(answer, BlockType.PARAGRAPH)
    paragraph_block_invalid = '1. Line Item 1\n2. Line Item 2\n3. Line Item 3'
    answer = block_to_block_type(paragraph_block_invalid)
    self.assertNotEqual(answer, BlockType.PARAGRAPH)

  def test_paragraphs(self):
    md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

    node = markdown_to_html_node(md)
    html = node.to_html()
    self.assertEqual(
        html,
        "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
    )


  def test_codeblock(self):
    md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

    node = markdown_to_html_node(md)
    html = node.to_html()
    self.assertEqual(
        html,
        "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
    )
# CH5 - L2
# Unit Tests for the extraction_title() method
  def test_title_extraction(self):
    title = extract_title('# Hello    ')
    self.assertEqual(title, 'Hello')

  def test_title_extraction_02(self):
    title = extract_title('Hello\n#  This is a title  \n## This is the second header')
    self.assertEqual(title, 'This is a title')
  
  def test_title_extraction_error(self):
    with self.assertRaises(Exception):
      title = extract_title('Hello\n  This is a title  \n## This is the second header')

if __name__ == "__main__":
    unittest.main()