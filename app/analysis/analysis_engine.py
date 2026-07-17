from app.analysis.language_detector import detect_language

from app.analysis.ast_parser import parse_python

from app.analysis.ast_visitor import visit

from app.analysis.security_mapper import map_features

from app.analysis.rule_engine import evaluate
from app.analysis.evidence_engine import (
    save_findings
)

def analyze_changed_file(
    changed_file
):

    if changed_file.patch is None:

        return []

    language = detect_language(
        changed_file.filename
    )

    if language != "python":

        return []

    tree = parse_python(
        changed_file.patch
    )

    ast_features = visit(
        tree,
        changed_file.patch
    )

    security_features = map_features(
        ast_features
    )

    findings = evaluate(
        security_features
    )

    return findings