SECURITY_MAP = {

    "cursor.execute": "DATABASE_QUERY",

    "cursor.executemany": "DATABASE_QUERY",

    "jwt.encode": "JWT_AUTH",

    "jwt.decode": "JWT_AUTH",

    "bcrypt.hashpw": "PASSWORD_HASHING",

    "bcrypt.checkpw": "PASSWORD_HASHING",

    "os.system": "COMMAND_EXECUTION",

    "subprocess.run": "COMMAND_EXECUTION",

    "eval": "DANGEROUS_FUNCTION",

    "exec": "DANGEROUS_FUNCTION"
}


def map_features(ast_features):

    results = []

    for feature in ast_features:

        feature_name = SECURITY_MAP.get(
            feature["node_name"]
        )

        if feature_name:

            results.append({

                "feature_type": feature_name,

                "node_type": feature["node_type"],

                "node_name": feature["node_name"],

                "line_number": feature["line_number"],

                "confidence": 100

            })

    return results