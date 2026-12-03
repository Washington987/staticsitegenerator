from textnode import TextNode, TextType
import re


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, test_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        split_text = node.text.split(delimiter)
        if len(split_text) % 2 == 0:
            raise Exception("invalid Markdown syntax")
        for i in range(len(split_text)):
            text = split_text[i]
            if len(text) == 0:
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(text, TextType.TEXT))
            else:
                new_nodes.append(TextNode(text, test_type))
    return new_nodes

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        if len(images) == 0:
            new_nodes.append(node)
            continue
        text = node.text
        for image_alt, image_link in images:
            before_text, after_text = text.split(f"![{image_alt}]({image_link})", 1)
            if len(before_text) > 0:
                new_nodes.append(TextNode(before_text, TextType.TEXT))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            text = after_text
        if len(text) > 0:
            new_nodes.append(TextNode(text, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if len(links) == 0:
            new_nodes.append(node)
            continue
        text = node.text
        for link_anchor, link_url in links:
            before_text, after_text = text.split(f"[{link_anchor}]({link_url})", 1)
            if len(before_text) > 0:
                new_nodes.append(TextNode(before_text, TextType.TEXT))
            new_nodes.append(TextNode(link_anchor, TextType.LINK, link_url))
            text = after_text
        if len(text) > 0:
            new_nodes.append(TextNode(text, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    base_node = TextNode(text, TextType.TEXT)
    split_bold_nodes = split_nodes_delimiter([base_node], "**", TextType.BOLD)
    split_italic_nodes = split_nodes_delimiter(split_bold_nodes, "_", TextType.ITALIC)
    split_code_nodes = split_nodes_delimiter(split_italic_nodes, "`", TextType.CODE)
    split_image_nodes = split_nodes_image(split_code_nodes)
    split_link_nodes = split_nodes_link(split_image_nodes)
    return split_link_nodes
