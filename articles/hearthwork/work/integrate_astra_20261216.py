"""Put the reviewed Astra text (B070 to the end) into the working text and rebuild its HTML copy.

  python3 integrate_astra_20261216.py
"""
import os
import re

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..")


def html_copy(md, title):
    m = re.sub(r"<!-- B\w+ -->\n", "", md).replace("> PULLQUOTE: ", "> ")
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>%s</title></head><body>\n%s\n</body></html>\n'
            % (title, markdown.markdown(m)))


def main():
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = open(f, encoding="utf-8").read()
    head = md.split("<!-- B070 -->")[0]
    new = open(os.path.join(A, "checks", "astra-20261216", "reviewed-B070-end.md"), encoding="utf-8").read()
    md = head + new.rstrip("\n") + "\n"
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(
        html_copy(md, "Hearthwork, working text 2026-12-16"))
    print(len(md.split()), "words")


if __name__ == "__main__":
    main()
