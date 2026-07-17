import os


LANGUAGE_MAP = {

    ".py": "python",

    ".java": "java",

    ".js": "javascript"

}


def detect_language(filename):

    extension = os.path.splitext(filename)[1].lower()

    return LANGUAGE_MAP.get(
        extension,
        None
    )