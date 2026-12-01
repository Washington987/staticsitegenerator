import unittest
from textnode import TextNode, TextType
from inline import split_nodes_delimiter, extract_markdown_images, extract_markdown_links


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_split_single_node(self):
        old_nodes = [TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bolded phrase", TextType.BOLD),
            TextNode(" in the middle", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_single_node_at_start(self):
        old_nodes = [TextNode("**This is bold text** with normal text at the end", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is bold text", TextType.BOLD),
            TextNode(" with normal text at the end", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)
    
    def test_split_single_node_at_end(self):
        old_nodes = [TextNode("This is text that ends with a **bolded phrase**", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is text that ends with a ", TextType.TEXT),
            TextNode("bolded phrase", TextType.BOLD)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_single_node_fully_encompassed(self):
        old_nodes = [TextNode("**This is entire text is bold**", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected_nodes = [TextNode("This is entire text is bold", TextType.BOLD)]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_single_node_with_multiple_delimited_sections(self):
        old_nodes = [TextNode("This is normal text and **this is bold text** followed by normal text **and then bold text again** until finally ending with normal text", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is normal text and ", TextType.TEXT),
            TextNode("this is bold text", TextType.BOLD),
            TextNode(" followed by normal text ", TextType.TEXT),
            TextNode("and then bold text again", TextType.BOLD),
            TextNode(" until finally ending with normal text", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_single_node_at_start_and_end(self):
        old_nodes = [TextNode("**This is bold text at the start** followed by normal text in the middle **and then bold text at the end**", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is bold text at the start", TextType.BOLD),
            TextNode(" followed by normal text in the middle ", TextType.TEXT),
            TextNode("and then bold text at the end", TextType.BOLD)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_single_node_without_delimiters(self):
        old_nodes = [TextNode("This is just completely normal text", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, old_nodes)

    def test_split_single_italic_node(self):
        old_nodes = [TextNode("This is italic text with an **unsupported nested bolded phrase** in the middle", TextType.ITALIC)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, old_nodes)

    def test_split_multiple_nodes(self):
        old_nodes = [
            TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT),
            TextNode("**This is bold text** with normal text at the end", TextType.TEXT),
            TextNode("This is text that ends with a **bolded phrase**", TextType.TEXT),
            TextNode("This is just completely normal text", TextType.TEXT),
            TextNode("This is italic text with an **unsupported nested bolded phrase** in the middle", TextType.ITALIC)
        ]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bolded phrase", TextType.BOLD),
            TextNode(" in the middle", TextType.TEXT),
            TextNode("This is bold text", TextType.BOLD),
            TextNode(" with normal text at the end", TextType.TEXT),
            TextNode("This is text that ends with a ", TextType.TEXT),
            TextNode("bolded phrase", TextType.BOLD),
            TextNode("This is just completely normal text", TextType.TEXT),
            TextNode("This is italic text with an **unsupported nested bolded phrase** in the middle", TextType.ITALIC)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_nodes_with_multiple_delimiters(self):
        old_nodes = [TextNode("This is text with a **bolded phrase** and an _italicised phrase_ in the middle", TextType.TEXT)]
        bold_pass = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(bold_pass, "_", TextType.ITALIC)
        expected_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bolded phrase", TextType.BOLD),
            TextNode(" and an ", TextType.TEXT),
            TextNode("italicised phrase", TextType.ITALIC),
            TextNode(" in the middle", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_nodes_with_multiple_subsequent_delimiters(self):
        old_nodes = [TextNode("This is text with a **bolded phrase, **_an italicised phrase, _`and a code block` in the middle", TextType.TEXT)]
        bold_pass = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        italic_pass = split_nodes_delimiter(bold_pass, "_", TextType.ITALIC)
        new_nodes = split_nodes_delimiter(italic_pass, "`", TextType.CODE)
        expected_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bolded phrase, ", TextType.BOLD),
            TextNode("an italicised phrase, ", TextType.ITALIC),
            TextNode("and a code block", TextType.CODE),
            TextNode(" in the middle", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)


class TestExtractImagesAndLinks(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://orteil.dashnet.org/cookieclicker/)"
        )
        self.assertListEqual([("link", "https://orteil.dashnet.org/cookieclicker/")], matches)

    # I should write more tests, but I think this is fine for noe


if __name__ == "__main__":
    unittest.main()
