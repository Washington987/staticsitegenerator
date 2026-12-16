from website import copy_directory_contents


def main() -> None:
    print("Copying the contents of the static directory to the public directory")
    copy_directory_contents("./static", "./public")

main()
