from app.analysis.ast_parser import parse_python
with open('test.py', 'r') as f:
    code = f.read()
tree = parse_python(code)
print(tree.root_node)
