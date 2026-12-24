from website import copy_directory_contents, generate_pages_recursive


def main() -> None:
    print("Copying the contents of the static directory to the public directory")
    copy_directory_contents("./static", "./public")
    generate_pages_recursive("./content", "./template.html", "./public")

main()