import os
import shutil
from blocks import markdown_to_html_node


def copy_directory_contents(source: str, dest: str):
    if not os.path.exists(source):
        raise Exception("source path does not exist")
    if not os.path.isdir(source):
        raise Exception("source path is not a directory")
    
    if os.path.exists(dest):
        if not os.path.isdir(dest):
            raise Exception("destination path is not a directory")
        print(f"Deleting destination directory: {dest}")
        shutil.rmtree(dest)
    print(f"Making destination directory: {dest}")
    os.mkdir(dest)

    source_entries = os.listdir(source)
    for entry in source_entries:
        entry_source_path = os.path.join(source, entry)
        entry_dest_path  = os.path.join(dest, entry)
        if os.path.isfile(entry_source_path):
            print(f"Copying file {entry_source_path} to {entry_dest_path}")
            shutil.copy(entry_source_path, entry_dest_path)
        elif os.path.isdir(entry_source_path):
            copy_directory_contents(entry_source_path, entry_dest_path)
        else:
            raise Exception(f"{entry_source_path} is neither a file nor a directory")

def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# ") and len(line) > 2:
            return line[2:].strip()
    raise Exception("there is no h1 header in the markdown file")

def generate_page(from_path: str, template_path: str, dest_path: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    markdown = ""
    template = ""
    with open(from_path) as markdown_file:
        markdown = markdown_file.read()
    with open(template_path) as template_file:
        template = template_file.read()
    content = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    html = template.replace("{{ Title }}", title)
    html = html.replace("{{ Content }}", content)
    with open(dest_path, "w") as html_file:
        html_file.write(html)

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str):
    if not os.path.exists(dir_path_content):
        raise Exception("content dir path does not exist")
    if not os.path.isdir(dir_path_content):
        raise Exception("content dir path is not a directory")
    
    if not os.path.exists(template_path):
        raise Exception("template path does not exist")
    if not os.path.isfile(template_path):
        raise Exception("template path is not a file")
    
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    if not os.path.isdir(dest_dir_path):
        raise Exception("destination dir path is not a directory")
    
    content_entries = os.listdir(dir_path_content)
    for entry in content_entries:
        entry_content_path = os.path.join(dir_path_content, entry)
        entry_dest_path  = os.path.join(dest_dir_path, entry)
        if os.path.isfile(entry_content_path):
             entry_dest_path = entry_dest_path.replace(".md", ".html")
             generate_page(entry_content_path, template_path, entry_dest_path)
        elif os.path.isdir(entry_content_path):
             generate_pages_recursive(entry_content_path, template_path, entry_dest_path)