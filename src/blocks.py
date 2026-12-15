from enum import Enum
from htmlnode import HTMLNode, ParentNode
from inline import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    return [block.strip() for block in blocks if block.strip() != ""]

def block_to_block_type(block: str) -> BlockType:
    # Check if block is a heading
    if block[0] == "#" and " " in block:
        hashes, _ = block.split(" ", 1)
        if len(hashes) < 7:
            is_heading = True
            for i in range(len(hashes)):
                if block[i] != "#":
                    is_heading = False
                    break
            if is_heading:
                return BlockType.HEADING
    # Check if block is a multiline code block
    if len(block) >= 8 and block[:4] == "```\n" and block[-4:] == "\n```":
        return BlockType.CODE
    # Check if block is a quote block, an unordered list, or an ordered list
    is_quote_block, is_unordered_list, is_ordered_list = True, True, True
    lines = block.split("\n")
    for i, line in enumerate(lines):
        if not is_quote_block and not is_unordered_list and not is_ordered_list:
            break
        if is_quote_block and line[0] != ">":
            is_quote_block = False
        if is_unordered_list and (len(line) < 2 or line[:2] != "- "):
            is_unordered_list = False
        if is_ordered_list and (len(line) < 3 or line[:3] != f"{i + 1}. "):
            is_ordered_list = False
    if is_quote_block:
        return BlockType.QUOTE
    if is_unordered_list:
        return BlockType.UNORDERED_LIST
    if is_ordered_list:
        return BlockType.ORDERED_LIST
    # The block didn't fit any of the above types, so it is just a paragraph
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> HTMLNode:
    block_nodes = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        match block_to_block_type(block):
            case BlockType.PARAGRAPH:
                block_nodes.append(paragraph_to_html_node(block))
            case BlockType.HEADING:
                block_nodes.append(heading_to_html_node(block))
            case BlockType.CODE:
                block_nodes.append(code_to_html_node(block))
            case BlockType.QUOTE:
                block_nodes.append(quote_to_html_node(block))
            case BlockType.UNORDERED_LIST:
                block_nodes.append(unordered_list_to_html_node(block))
            case BlockType.ORDERED_LIST:
                block_nodes.append(ordered_list_to_html_node(block))
    return ParentNode("div", block_nodes)

def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for text_node in text_nodes:
        html_nodes.append(text_node_to_html_node(text_node))
    return html_nodes

def paragraph_to_html_node(paragraph: str) -> HTMLNode:
    text = paragraph.replace("\n", " ")
    children = text_to_children(text)
    return ParentNode("p", children)

def heading_to_html_node(heading: str) -> HTMLNode:
    hashes, text = heading.split(" ", 1)
    heading_number = len(hashes)
    children = text_to_children(text)
    return ParentNode(f"h{heading_number}", children)

def code_to_html_node(code: str) -> HTMLNode:
    text = code[4:-3]
    code_node = text_node_to_html_node(TextNode(text, TextType.CODE))
    return ParentNode("pre", [code_node])

def quote_to_html_node(quote: str) -> HTMLNode:
    text_lines = []
    quote_lines = quote.split("\n")
    for line in quote_lines:
        if len(line) > 1 and line[1] == " ":
            text_lines.append(line[2:])
        else:
            text_lines.append(line[1:])
    text = "\n".join(text_lines)
    children = text_to_children(text)
    return ParentNode("blockquote", children)

def unordered_list_to_html_node(unordered_list: str) -> HTMLNode:
    list_item_nodes = []
    unordered_list_lines = unordered_list.split("\n")
    for line in unordered_list_lines:
        children = text_to_children(line[2:])
        list_item_nodes.append(ParentNode("li", children))
    return ParentNode("ul", list_item_nodes)

def ordered_list_to_html_node(ordered_list: str) -> HTMLNode:
    list_item_nodes = []
    ordered_list_lines = ordered_list.split("\n")
    for line in ordered_list_lines:
        children = text_to_children(line[3:])
        list_item_nodes.append(ParentNode("li", children))
    return ParentNode("ol", list_item_nodes)
