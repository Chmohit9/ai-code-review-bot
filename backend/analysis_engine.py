import re


# --------------------------------------------
# Helper: Detect TODO comments
# --------------------------------------------

def detect_todo_comments(code):

    todos = []

    lines = code.split("\n")

    for i, line in enumerate(lines):

        if "TODO" in line or "FIXME" in line:

            todos.append({
                "line": i + 1,
                "issue": "TODO or FIXME comment left in code"
            })

    return todos


# --------------------------------------------
# Helper: Detect long functions
# --------------------------------------------

def detect_large_functions(code):

    issues = []

    lines = code.split("\n")

    function_start = None
    line_count = 0

    for i, line in enumerate(lines):

        if line.strip().startswith("def "):

            if function_start is not None and line_count > 40:

                issues.append({
                    "line": function_start,
                    "issue": "Function too long (>40 lines)"
                })

            function_start = i + 1
            line_count = 0

        if function_start is not None:
            line_count += 1

    return issues


# --------------------------------------------
# Helper: Detect nested loops
# --------------------------------------------

def detect_nested_loops(code):

    issues = []

    lines = code.split("\n")

    for i in range(len(lines) - 1):

        if "for " in lines[i] and "for " in lines[i + 1]:

            issues.append({
                "line": i + 1,
                "issue": "Possible nested loop detected (may cause O(n^2) complexity)"
            })

    return issues


# --------------------------------------------
# Helper: Detect hardcoded secrets
# --------------------------------------------

def detect_hardcoded_secrets(code):

    issues = []

    patterns = [
        r"password\s*=",
        r"api_key\s*=",
        r"secret\s*="
    ]

    lines = code.split("\n")

    for i, line in enumerate(lines):

        for pattern in patterns:

            if re.search(pattern, line.lower()):

                issues.append({
                    "line": i + 1,
                    "issue": "Possible hardcoded secret detected"
                })

    return issues


# --------------------------------------------
# Basic complexity estimation
# --------------------------------------------

def estimate_complexity(code):

    complexity = 0

    keywords = [
        "if ",
        "for ",
        "while ",
        "elif ",
        "case ",
        "except "
    ]

    for keyword in keywords:

        complexity += code.count(keyword)

    return complexity


# --------------------------------------------
# Main Static Analysis Function
# --------------------------------------------

def run_static_analysis(filename, code):

    issues = []

    # run detectors

    issues.extend(detect_todo_comments(code))

    issues.extend(detect_large_functions(code))

    issues.extend(detect_nested_loops(code))

    issues.extend(detect_hardcoded_secrets(code))

    complexity = estimate_complexity(code)

    result = {
        "file": filename,
        "complexity": complexity,
        "issues": issues
    }

    return result