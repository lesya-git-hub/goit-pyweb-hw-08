from models import Author, Quote


def print_quotes(quotes):
    if not quotes:
        print("No quotes found.")
        return

    for quote in quotes:
        print(f"{quote.quote} — {quote.author.fullname}")


def search_by_name(value):
    author = Author.objects(fullname__icontains=value).first()

    if not author:
        print("Author not found.")
        return

    quotes = Quote.objects(author=author)
    print_quotes(quotes)


def search_by_tag(value):
    quotes = Quote.objects(tags__icontains=value)
    print_quotes(quotes)


def search_by_tags(value):
    tags = value.split(",")
    quotes = Quote.objects(tags__in=tags)
    print_quotes(quotes)


def main():
    while True:
        command = input("Enter command: ").strip()

        if command == "exit":
            print("Goodbye!")
            break

        if ":" not in command:
            print("Invalid command format.")
            continue

        key, value = command.split(":", 1)
        key = key.strip()
        value = value.strip()

        if key == "name":
            search_by_name(value)
        elif key == "tag":
            search_by_tag(value)
        elif key == "tags":
            search_by_tags(value)
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()