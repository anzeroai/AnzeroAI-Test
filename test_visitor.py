from app.analysis.ast_parser import parse_python
from app.analysis.ast_visitor import visit

code = """
import jwt
import bcrypt

cursor.execute(query)

jwt.encode(data)

bcrypt.hashpw(password)
"""

tree = parse_python(code)

features = visit(tree, code)

for feature in features:
    print(feature)