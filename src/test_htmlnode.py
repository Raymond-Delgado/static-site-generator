import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestTextNode(unittest.TestCase):
  def test_eq(self):
    node_child = HTMLNode('p', 'Test Paragrah')
    node_one = HTMLNode('p', 'Test Paragrah', [node_child])
    node_two = HTMLNode('p', 'Test Paragrah', [node_child])
    self.assertEqual(node_one, node_two)
  
  def test_two(self):
    TEST_OUTPUT = ' href="https://www.google.com" target="_blank"'
    node = HTMLNode('p','Test Paragraph', [], {'href': 'https://www.google.com', 'target':'_blank'})
    self.assertEqual(TEST_OUTPUT, node.props_to_html())
  
  def test_three(self):
    node_child = HTMLNode('p', 'Test Paragrah')
    node_one = HTMLNode('p', 'Test Paragrah', [node_child])
    node_two = HTMLNode('p', 'Test Paragrah', [])
    self.assertNotEqual(node_one, node_two)

  def test_leaf_to_html_p(self):
    node = LeafNode("p", "Hello, world!")
    self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

  def test_leaf_to_html_p(self):
    node = LeafNode("p", "Hello, world!")
    self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

  def test_leaf_error(self):
    node = LeafNode(None, None, None)
    with self.assertRaises(ValueError):
      node.to_html()

  def test_leaf_no_tag(self):
    node = LeafNode(None, 'Test Text')
    self.assertEqual(node.to_html(), node.value)

  def test_to_html_with_children(self):
    child_node = LeafNode("span", "child")
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


  def test_to_html_with_grandchildren(self):
    grandchild_node = LeafNode("b", "grandchild")
    child_node = ParentNode("span", [grandchild_node])
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(
        parent_node.to_html(),
        "<div><span><b>grandchild</b></span></div>",
    )

if __name__ == "__main__":
    unittest.main()