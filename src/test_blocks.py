import unittest
from blocks import *


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_with_whitespace(self):
        md = """
  This is **bolded** paragraph     

    This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line        

            - This is a list
- with items    
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


class TestBlockToBlockType(unittest.TestCase):
    def test_heading_block_variations(self):
        test_blocks = [
            "# Heading 1",
            "## Heading 2",
            "### Heading 3",
            "#### Heading 4",
            "##### Heading 5",
            "###### Heading 6",
            "# ",
            "###### ",
            """### This
is
a
multiline
heading""",
            "####### Too many hashes",
            "###No space"
        ]
        test_block_types = []
        for block in test_blocks:
            test_block_types.append(block_to_block_type(block))
        self.assertListEqual(
            [
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.HEADING,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH
            ],
            test_block_types
        )

    def test_code_block_variations(self):
        test_blocks = [
            """```
```""",
            """```
Test code```""",
            """```
Multiline
Test
Code```""",
            """```
Multiline test code
Ending on a new line
```""",
            """```No 
Beginning
Newline
Is
Bad```""",
            """``
Missing one starting backtick is bad```""",
            """```
Missing one ending backtick is bad``""",
            """````
One extra starting backtick is bad```""",
            """```
Extra ending backticks should still work`````"""
        ]
        test_block_types = []
        for block in test_blocks:
            test_block_types.append(block_to_block_type(block))
        self.assertListEqual(
            [
                BlockType.CODE,
                BlockType.CODE,
                BlockType.CODE,
                BlockType.CODE,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.CODE
            ],
            test_block_types
        )

    def test_quote_block_variations(self):
        test_blocks = [
            "> Single quote",
            ">Single quote without starting space",
            """> Multiline
> Test
> Quote""",
            """>Multiline
> Test quote
>With and without
>     Spaces""",
            ">",
            """>
>A multiline quote with
> 
>
> empty lines""",
            """> A multiline
> quote
with a missing greater-than symbol
> is bad""",
            """> A multiline quote
> with the last line
> missing a greater-than symbol
is bad""",
            """A multiline quote
> with the first line
> missing a greater-than symbol
> is bad"""
        ]
        test_block_types = []
        for block in test_blocks:
            test_block_types.append(block_to_block_type(block))
        self.assertListEqual(
            [
                BlockType.QUOTE,
                BlockType.QUOTE,
                BlockType.QUOTE,
                BlockType.QUOTE,
                BlockType.QUOTE,
                BlockType.QUOTE,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH
            ],
            test_block_types
        )

    def test_unordered_list_block_variations(self):
        test_blocks = [
            "- ",
            "- Single item unordered list",
            """- Multiple
- Item
- Unordered
- List""",
            """- Multplie item
- 
- Unordered list
- 
- 
- With empty item lines""",
            "-No starting space is bad",
            "-",
            """- An unordered list
- With a
Missing dash
- Is bad""",
            """- An unordered list
- With the last item
Missing a dash is bad""",
            """An unordered list
- With the first item
- Missing a dash is bad""",
            """- An unordered list
- With a
-Missing space after the dash
- Is bad""",
            """- An unordered list
- With the last item
-Missing a space after the dash is bad""",
            """-An unordered list
- With the first item
- Missing a space after the dash is bad""",
        ]
        test_block_types = []
        for block in test_blocks:
            test_block_types.append(block_to_block_type(block))
        self.assertListEqual(
            [
                BlockType.UNORDERED_LIST,
                BlockType.UNORDERED_LIST,
                BlockType.UNORDERED_LIST,
                BlockType.UNORDERED_LIST,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH
            ],
            test_block_types
        )

    def test_ordered_list_block_variations(self):
        test_blocks = [
            "1. ",
            "1. Single item ordered list",
            """1. Multiple
2. Item
3. Ordered
4. List""",
            """1. Multplie item
2. 
3. Ordered list
4. 
5. 
6. With empty item lines""",
            "1.No starting space is bad",
            "1.",
            "1 No . is bad",
            "1 ",
            """1. An ordered list
2. With a
3.Missing space
4. Is bad""",
            """1. An ordered list
2. With the last item
3.Missing a space is bad""",
            """1.An ordered list
2. With the first item
3. Missing a space is bad""",
            """1. An ordered list
2. With a
3 Missing .
4. Is bad""",
            """1. An ordered list
2. With the last item
3 Missing a . is bad""",
            """1 An ordered list
2. With the first item
3. Missing a . is bad""",
            """2. An ordered list
3. That doesn't start
4. with 1 is bad""",
            """1. An ordered list
3. That skips a number
4. Is bad""",
            """1. An ordered list
2. That repeats
2. A number
3. Is bad""",
            """1. An ordered list
2. That mistakes
7. One number
4. Is bad"""
        ]
        test_block_types = []
        for block in test_blocks:
            test_block_types.append(block_to_block_type(block))
        self.assertListEqual(
            [
                BlockType.ORDERED_LIST,
                BlockType.ORDERED_LIST,
                BlockType.ORDERED_LIST,
                BlockType.ORDERED_LIST,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH
            ],
            test_block_types
        )

    def test_paragraph_block_variations(self):
        test_blocks = [
            " ",
            "This is a paragraph",
            """This
is
a
multiline
paragraph"""
        ]
        test_block_types = []
        for block in test_blocks:
            test_block_types.append(block_to_block_type(block))
        self.assertListEqual(
            [
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH,
                BlockType.PARAGRAPH
            ],
            test_block_types
        )


if __name__ == "__main__":
    unittest.main()
