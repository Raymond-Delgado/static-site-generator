import unittest
import re
from textnode import TextNode
from htmlnode import LeafNode
from textnode_methods import *


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_two(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node3 = TextNode('This is a text node', TextType.IMAGE)
        self.assertNotEqual(node, node3)

    def test_three(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node.url, None)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
    
    def test_text_node_error(self):
        node = TextNode('test', 'None', None)
        with self.assertRaises(Exception):
            html_node = text_node_to_html_node(node)
    
    def test_delimiter(self):
        node1 = TextNode('This is text with a **bold** text', TextType.TEXT)
        answer1 = split_nodes_delimiter([node1], '**', TextType.BOLD)
        self.assertEqual(answer1, [
            TextNode('This is text with a ', TextType.TEXT),
            TextNode('bold', TextType.BOLD),
            TextNode(' text', TextType.TEXT)
        ])

        node2 = TextNode('This is text with a _italic_ text', TextType.TEXT)
        answer2 = split_nodes_delimiter([node2], '_', TextType.ITALIC)
        self.assertEqual(answer2, [
            TextNode('This is text with a ', TextType.TEXT),
            TextNode('italic', TextType.ITALIC),
            TextNode(' text', TextType.TEXT)
        ])

        node3 = TextNode('This is text with a `code` text', TextType.TEXT)
        answer3 = split_nodes_delimiter([node3], '`', TextType.CODE)
        self.assertEqual(answer3, [
            TextNode('This is text with a ', TextType.TEXT),
            TextNode('code', TextType.CODE),
            TextNode(' text', TextType.TEXT)
        ])

    def test_delimiter_skip(self):
        node1 = TextNode('****Test', TextType.TEXT)
        answer1 = split_nodes_delimiter([node1], '**', TextType.BOLD)
        self.assertEqual(answer1, [
            TextNode('Test', TextType.TEXT)
        ])

        node2 = TextNode('Test****', TextType.TEXT)
        answer2 = split_nodes_delimiter([node2], '**', TextType.BOLD)
        self.assertEqual(answer2, [
            TextNode('Test', TextType.TEXT)
        ])
    
    def test_delimiter_error(self):
        node1 = TextNode('*Test**Text', TextType.TEXT)
        with self.assertRaises(ValueError):
            answer1 = split_nodes_delimiter([node1], '**', TextType.BOLD)
    
    def test_node_skip(self):
        node1 = TextNode('**Bold Text**', TextType.BOLD)
        node2 = TextNode('_Italic Text_', TextType.ITALIC)
        node3 = TextNode('`Code Text`', TextType.CODE)

        test_list = [node1, node2, node3]
        answer = split_nodes_delimiter(test_list, '**', TextType.BOLD)
        self.assertEqual(test_list, answer)
    
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images_false(self):
        matches = extract_markdown_images(
            "This is text with an [image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertNotEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )
    
    def test_text_to_node(self):
        text = 'This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)'
        answer = text_to_textnodes(text)
        self.assertListEqual(answer, [
    TextNode("This is ", TextType.TEXT),
    TextNode("text", TextType.BOLD),
    TextNode(" with an ", TextType.TEXT),
    TextNode("italic", TextType.ITALIC),
    TextNode(" word and a ", TextType.TEXT),
    TextNode("code block", TextType.CODE),
    TextNode(" and an ", TextType.TEXT),
    TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
    TextNode(" and a ", TextType.TEXT),
    TextNode("link", TextType.LINK, "https://boot.dev"),
])

if __name__ == "__main__":
    unittest.main()