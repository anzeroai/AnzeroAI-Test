def analyze_commit(commit_id):

    files = get_changed_files(commit_id)

    for file in files:

        tree = parse(file.patch)

        ast_features = visit(tree)

        security_features = map_features(ast_features)

        findings = evaluate(security_features)

        save_evidence(findings)