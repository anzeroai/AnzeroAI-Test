from tree_sitter import Language, Parser
from tree_sitter_python import language as python_language

parser = Parser()

parser.language = Language(python_language())


def parse_python(code: str):

    tree = parser.parse(
        bytes(code, "utf8")
    )

    return tree
def walk(node):

    yield node

    for child in node.children:
        yield from walk(child)