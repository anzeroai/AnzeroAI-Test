from app.analysis.ast_utils import walk


def visit(tree, source_code):

    features = []

    source = source_code.encode("utf8")

    for node in walk(tree.root_node):

        if node.type != "call":
            continue

        function_node = node.child_by_field_name("function")

        if function_node is None:
            continue

        function_name = source[
            function_node.start_byte:function_node.end_byte
        ].decode("utf8")

        features.append({

            "node_type": "call",

            "node_name": function_name,

            "line_number": function_node.start_point[0] + 1

        })

    return features