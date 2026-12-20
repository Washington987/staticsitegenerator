from website import copy_directory_contents, generate_page


def main() -> None:
    print("Copying the contents of the static directory to the public directory")
    copy_directory_contents("./static", "./public")
    generate_page("./content/index.md", "./template.html", "./public/index.html")

main()
