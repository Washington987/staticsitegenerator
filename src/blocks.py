from enum import Enum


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
    if len(block) >= 7 and block[:4] == "```\n" and block[-3:] == "```":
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
