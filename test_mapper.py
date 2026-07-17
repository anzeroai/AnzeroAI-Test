from app.analysis.ast_parser import parse_python
from app.analysis.ast_visitor import visit
from app.analysis.security_mapper import map_features

code = """
import jwt
import bcrypt

cursor.execute(query)

jwt.encode(data)

bcrypt.hashpw(password)
"""

tree = parse_python(code)

ast_features = visit(tree, code)

security_features = map_features(ast_features)

for feature in security_features:
    print(feature)