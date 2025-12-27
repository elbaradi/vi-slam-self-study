import re


FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})")


def _convert_inline_math(line):
    out = []
    i = 0
    in_code = False
    code_delim = ""

    while i < len(line):
        ch = line[i]
        if ch == "`":
            run = 1
            while i + run < len(line) and line[i + run] == "`":
                run += 1
            delim = "`" * run
            if in_code and delim == code_delim:
                in_code = False
                code_delim = ""
            elif not in_code:
                in_code = True
                code_delim = delim
            out.append(delim)
            i += run
            continue

        if not in_code and ch == "$":
            if i + 1 < len(line) and line[i + 1] == "$":
                out.append("$$")
                i += 2
                continue
            if i > 0 and line[i - 1] == "\\":
                out.append("$")
                i += 1
                continue
            j = i + 1
            while j < len(line):
                if line[j] == "\\":
                    j += 2
                    continue
                if line[j] == "$" and not (j + 1 < len(line) and line[j + 1] == "$"):
                    break
                j += 1
            if j < len(line):
                content = line[i + 1:j]
                if content.startswith("`") and content.endswith("`"):
                    out.append("$" + content + "$")
                else:
                    out.append("$`" + content + "`$")
                i = j + 1
                continue

        out.append(ch)
        i += 1

    return "".join(out)


def _convert_math_blocks(markdown_text):
    lines = markdown_text.splitlines()
    out = []
    in_fence = False
    fence_delim = ""
    in_math_block = False

    for line in lines:
        stripped = line.strip()
        fence_match = FENCE_RE.match(line)
        if fence_match and not in_math_block:
            fence_delim = fence_match.group(2)
            in_fence = not in_fence
            out.append(line)
            continue

        if in_fence:
            out.append(line)
            continue

        if stripped.startswith("```math") or stripped.startswith("~~~math"):
            out.append(line)
            continue

        if stripped == "$$":
            if not in_math_block:
                in_math_block = True
                out.append("```math")
            else:
                in_math_block = False
                out.append("```")
            continue

        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            content = stripped[2:-2].strip()
            out.append("```math")
            out.append(content)
            out.append("```")
            continue

        if in_math_block:
            out.append(line)
        else:
            out.append(_convert_inline_math(line))

    return "\n".join(out)


def on_page_markdown(markdown, page, config, files):
    # Convert $...$ and $$...$$ to markdown-katex friendly syntax during build.
    return _convert_math_blocks(markdown)
