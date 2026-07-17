def walk(node):
    yield node

    for child in node.children:
        yield from walk(child)