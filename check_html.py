from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        if tag not in ['img', 'br', 'hr', 'input', 'meta', 'link']:
            self.tags.append(tag)

    def handle_endtag(self, tag):
        if tag not in ['img', 'br', 'hr', 'input', 'meta', 'link']:
            if self.tags and self.tags[-1] == tag:
                self.tags.pop()
            else:
                print(f"Mismatched tag: expected {self.tags[-1] if self.tags else 'None'}, got {tag}")

with open('command-hub.html', 'r', encoding='utf-8') as f:
    parser = MyHTMLParser()
    parser.feed(f.read())
    print("Remaining open tags:", parser.tags)
