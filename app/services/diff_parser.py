def parse_diff(raw_diff: str):

    if raw_diff is None:
        raw_diff = ""

    added_lines = 0
    deleted_lines = 0
    context_lines = 0

    for line in raw_diff.splitlines():

        if line.startswith("@@"):
            continue

        if line.startswith("+++"):
            continue

        if line.startswith("---"):
            continue

        if line.startswith("+"):
            added_lines += 1

        elif line.startswith("-"):
            deleted_lines += 1

        else:
            context_lines += 1

    return {

        "raw_diff": raw_diff,

        "added_lines": added_lines,

        "deleted_lines": deleted_lines,

        "context_lines": context_lines

    }