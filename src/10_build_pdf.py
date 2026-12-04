#!/usr/bin/env python3
"""
Stage 10: Typeset Research_Paper.md into a Publication-Ready Research_Paper.pdf
===============================================================================
Uses XeLaTeX (TeX Live 2024) with booktabs, tabularx, longtable, graphicx,
xurl, microtype, and hyperref to produce a clean journal-ready PDF containing
all 7 embedded figures and all 10 formatted tables directly from Research_Paper.md.

Outputs:
  Research_Paper.pdf (in project root)
  Manuscript_Assets/Research_Paper.tex (kept for reproducibility)
"""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def escape_latex_plain(text: str) -> str:
    """Escapes LaTeX special characters in plain prose (outside math/commands)."""
    replacements = [
        ("\\", r"\textbackslash{}"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    # Typographic cleanups safe in XeLaTeX
    text = text.replace("—", "---")
    text = text.replace("–", "--")
    text = text.replace("−", "$-$")
    text = text.replace("≈", r"$\approx$")
    return text


def is_identifier_code(span: str) -> bool:
    """True when backtick span is a file path, variable name, or record ID rather than stats/numbers."""
    if any(ext in span for ext in (".csv", ".py", ".md", ".json", ".png", ".yaml", ".tex")):
        return True
    if "/" in span and not re.match(r"^[\d./\s]+$", span):
        return True
    if any(prefix in span for prefix in ("BD-S", "SYN-I", "INT0", "INT1", "*_")):
        return True
    # Variable names with underscores (excluding statistical subscripts)
    stat_underscores = {"p_holm", "r_rb", "Mean_Gap", "Mean_Implementation", "Mean_Importance", "Formal_Gov", "Barrier_PressRes"}
    if "_" in span and span not in stat_underscores and not re.search(r"[=<>]", span):
        return True
    if span in ("Organisational_guidance", "AI_use_context", "AI_ethics_training", "Main_barrier",
                "Main_barrier_clean", "Organisation_type", "Organisation_size", "Experience", "Role",
                "Organisation_sector", "Response_ID", "AI_use_frequency", "Dataset/", "Results/",
                "config/", "Survey_Raw.csv", "Interview_Raw.csv", "Mean_Gap", "Mean_Implementation",
                "Mean_Importance"):
        return True
    return False


def format_stat_span(span: str) -> str:
    """Formats statistical/numerical backtick spans into clean journal roman/math text."""
    s = span.strip()
    # Exact special phrases
    if s in ('"I do not know"', '"Not applicable"', '"Yes, formal policies only"', '"Don\'t know"', "Don't know"):
        return escape_latex_plain(s)
    if s == "*":
        return "$^{*}$"

    # Replace Unicode/ASCII math operators carefully by tokenising or targeted substitution
    s = s.replace("−", "-")
    # Escape % and & first
    s = s.replace("%", r"\%").replace("&", r"\&")
    # Common statistical symbols
    s = re.sub(r"\bepsilon\^2\b", r"$\\varepsilon^2$", s)
    s = re.sub(r"\bchi\^2\b", r"$\\chi^2$", s)
    s = re.sub(r"\bR\^2\b", r"$R^2$", s)
    s = re.sub(r"\bAdj\.\s*\$R\^2\$", r"Adj.~$R^2$", s)
    s = re.sub(r"\brho\b", r"$\\rho$", s)
    s = re.sub(r"\bbeta\b", r"$\\beta$", s)
    s = re.sub(r"\balpha\b", r"$\\alpha$", s)
    s = re.sub(r"\bp_holm\b", r"$p_{\\mathrm{Holm}}$", s)
    s = re.sub(r"\|\s*r_rb\s*\|", r"$|r_{\\mathrm{rb}}|$", s)
    s = re.sub(r"\br_rb\b", r"$r_{\\mathrm{rb}}$", s)
    s = re.sub(r"\bdz\b", r"$d_z$", s)
    s = re.sub(r"\bMean_Gap\b", r"\\textit{Mean\\_Gap}", s)
    s = re.sub(r"\bMean_Implementation\b", r"\\textit{Mean\\_Implementation}", s)
    s = re.sub(r"\bMean_Importance\b", r"\\textit{Mean\\_Importance}", s)
    s = re.sub(r"\bGap_([A-Za-z_]+)", lambda m: r"\textit{Gap\_" + m.group(1).replace("_", r"\_") + "}", s)
    s = re.sub(r"\bImportance_\*", r"\\textit{Importance\\_*}", s)
    s = re.sub(r"\bImplementation_\*", r"\\textit{Implementation\\_*}", s)
    s = re.sub(r"\bGap_\*", r"\\textit{Gap\\_*}", s)
    s = s.replace("<=", r"$\le$").replace(">=", r"$\ge$").replace("->", r"$\rightarrow$")
    s = s.replace("–", "--").replace("—", "---")
    # Remaining standalone underscores inside variable names
    if "_" in s and not ("\\_" in s or "_{\\" in s):
        s = s.replace("_", r"\_")
    # Italicise single statistical letters like M =, SD =, Med =, N =, n =, p =, W =, U =, H =, F =, t =, k =
    s = re.sub(r"\b(SD|IQR|Med|CI|OLS|NS)\b", r"\1", s)
    s = re.sub(r"(?<![A-Za-z\\])(n|N|M|p|W|U|H|F|t|k|r)(?=\s*[=<>])", r"\\textit{\1}", s)
    s = re.sub(r"(?<![A-Za-z\\])(n|N)\s*=", r"\\textit{\1} =", s)
    s = re.sub(r"t\((\d+)\)", r"\\textit{t}(\1)", s)
    return s


def convert_inline(text: str, in_table: bool = False) -> str:
    """Converts Markdown inline formatting (code, bold, italic, URLs) into LaTeX.
    Protects backticks and URLs as placeholders first so **bold** / *italic* spans
    that wrap around `code` tokens still parse accurately."""
    placeholders: dict[str, str] = {}
    counter = 0

    def stash(kind: str, val: str) -> str:
        nonlocal counter
        key = f"ZZTOK{counter:04d}ZZ"
        counter += 1
        if kind == "url":
            placeholders[key] = r"\url{" + val + "}"
        else:
            if is_identifier_code(val):
                escaped = escape_latex_plain(val).replace(r"\_", r"\_\allowbreak{}")
                size_cmd = r"\scriptsize " if in_table else r"\small "
                placeholders[key] = r"\texttt{" + size_cmd + escaped + "}"
            else:
                placeholders[key] = format_stat_span(val)
        return key

    pattern = re.compile(r"(`[^`]+`|https?://[^\s\)\]>]+)")
    def _repl(m: re.Match[str]) -> str:
        tok = m.group(0)
        if tok.startswith("`"):
            return stash("code", tok[1:-1])
        return stash("url", tok)

    masked = pattern.sub(_repl, text)
    res = convert_plain_with_emphasis(masked)
    for key, latex_val in placeholders.items():
        res = res.replace(key, latex_val)
    res = res.replace("-\\textgreater{}", r"$\rightarrow$")
    res = res.replace("->", r"$\rightarrow$")
    return res


def convert_plain_with_emphasis(text: str) -> str:
    """Converts **bold** and *italic* in plain text while escaping LaTeX specials."""
    # Temporarily protect escaped \*
    text = text.replace(r"\*", "ESCAPEDASTERISK")
    parts: list[str] = []
    pos = 0
    # Match **...** allowing single *italic* inside, or standalone *...*
    emp_re = re.compile(r"(\*\*(?:[^*]|\*(?!\*))+?\*\*|\*[^*\n]+?\*)")
    for m in emp_re.finditer(text):
        if m.start() > pos:
            parts.append(escape_latex_plain(text[pos:m.start()]))
        seg = m.group(0)
        if seg.startswith("**"):
            inner = seg[2:-2]
            parts.append(r"\textbf{" + convert_plain_with_emphasis(inner.replace("ESCAPEDASTERISK", r"\*")) + "}")
        else:
            inner = seg[1:-1]
            parts.append(r"\textit{" + escape_latex_plain(inner).replace("ESCAPEDASTERISK", "*") + "}")
        pos = m.end()
    if pos < len(text):
        parts.append(escape_latex_plain(text[pos:]))
    return "".join(parts).replace("ESCAPEDASTERISK", "*")


def parse_table_rows(table_lines: list[str]) -> tuple[list[str], list[list[str]]]:
    def split_row(line: str) -> list[str]:
        s = line.strip()
        if s.startswith("|"):
            s = s[1:]
        if s.endswith("|"):
            s = s[:-1]
        cells = re.split(r"(?<!\\)\|", s)
        return [c.strip().replace(r"\|", "|") for c in cells]

    headers = split_row(table_lines[0])
    # Skip separator row (index 1)
    body = [split_row(l) for l in table_lines[2:]]
    return headers, body


def render_table(table_num: int, caption_line: str, table_lines: list[str], note_line: str | None = None) -> str:
    headers, rows = parse_table_rows(table_lines)
    cap_clean = re.sub(r"^\*\*Table \d+\.\*\*\s*", "", caption_line).strip()
    cap_tex = convert_inline(cap_clean, in_table=True)

    # Available textwidth on A4 with 0.75in left/right margins = 21.0 - 3.81 = 17.19cm.
    # Use ragged-right/left p-columns and tabularx X-columns so every table fits <= 17.0cm cleanly.
    col_specs: dict[int, tuple[str, str, bool]] = {
        # table_num: (colspec, fontsize, use_longtable)
        1: (r"L{1.8cm}L{1.9cm}rrL{5.6cm}X", r"\footnotesize", False),
        2: (r"L{4.2cm}L{6.2cm}rrR{2.4cm}", r"\footnotesize", True),
        3: (r"L{3.2cm}R{0.9cm}R{0.9cm}R{1.4cm}R{1.7cm}L{1.7cm}X", r"\footnotesize", False),
        4: (r"L{3.1cm}L{1.65cm}R{0.8cm}R{0.75cm}L{2.05cm}R{0.65cm}R{0.75cm}R{1.15cm}R{1.05cm}R{1.15cm}", r"\scriptsize", False),
        5: (r"L{2.55cm}R{0.75cm}R{1.45cm}L{1.9cm}R{0.95cm}L{1.8cm}R{1.15cm}R{1.55cm}R{1.15cm}R{1.4cm}", r"\scriptsize", False),
        6: (r"L{4.0cm}L{2.4cm}L{2.1cm}X R{1.2cm}L{1.85cm}".replace(" R", "R"), r"\footnotesize", False),
        7: (r"L{2.7cm}L{2.0cm}L{1.55cm}L{1.35cm}R{1.15cm}R{1.15cm}L{1.55cm}X", r"\scriptsize", False),
        8: (r"X R{3.35cm}R{1.15cm}R{3.35cm}R{1.15cm}", r"\footnotesize", False),
        9: (r"L{2.65cm}L{3.55cm}L{2.35cm}X L{1.65cm}", r"\scriptsize", False),
        10: (r"L{2.6cm}L{5.2cm}L{3.0cm}L{5.2cm}", r"\footnotesize", True),
    }
    colspec, fsize, use_lt = col_specs[table_num]

    header_tex = " & ".join(r"\textbf{" + convert_inline(h, in_table=True) + "}" for h in headers) + r" \\"
    body_tex_lines = []
    for r_idx, row in enumerate(rows):
        cells = [convert_inline(c, in_table=True) for c in row]
        body_tex_lines.append(" & ".join(cells) + r" \\")
        # Add subtle mid-spacing before new bold group in Tables 2, 4, 6, 7
        if table_num in (4,) and r_idx % 2 == 1 and r_idx < len(rows) - 1:
            body_tex_lines.append(r"\addlinespace[3pt]")

    note_tex = ""
    if note_line:
        note_clean = re.sub(r"^\*Note:\*\s*", "", note_line).strip()
        note_tex = "\n\\vspace{3pt}\n\\noindent{\\scriptsize\\textit{Note:} " + convert_inline(note_clean, in_table=True) + "}\n"

    # Note: Tables 4 & 5 have fixed columns summing < \textwidth, so wrap them in standard tabular if no X column
    use_tabularx = "X" in colspec
    tab_env = "tabularx" if use_tabularx else "tabular"
    tab_begin = (r"\begin{tabularx}{\textwidth}{" + colspec + "}") if use_tabularx else (r"\begin{tabular}{" + colspec + "}")
    tab_end = r"\end{tabularx}" if use_tabularx else r"\end{tabular}"

    if use_lt:
        out = [
            r"\begingroup",
            fsize,
            r"\setlength{\tabcolsep}{4pt}",
            r"\renewcommand{\arraystretch}{1.18}",
            r"\begin{longtable}{" + colspec + "}",
            r"\caption*{{\normalsize\textbf{Table " + str(table_num) + r".} " + cap_tex + r"}} \\",
            r"\toprule",
            header_tex,
            r"\midrule",
            r"\endfirsthead",
            r"\multicolumn{" + str(len(headers)) + r"}{l}{\footnotesize\textit{Table " + str(table_num) + r" (continued)}} \\",
            r"\toprule",
            header_tex,
            r"\midrule",
            r"\endhead",
            r"\bottomrule",
            r"\endfoot",
            *body_tex_lines,
            r"\end{longtable}",
            note_tex,
            r"\endgroup",
        ]
    else:
        out = [
            r"\begin{table}[htbp]",
            r"\centering",
            fsize,
            r"\setlength{\tabcolsep}{3pt}",
            r"\renewcommand{\arraystretch}{1.18}",
            r"\parbox{\textwidth}{\normalsize\textbf{Table " + str(table_num) + r".} " + cap_tex + "}",
            r"\vspace{4pt}",
            tab_begin,
            r"\toprule",
            header_tex,
            r"\midrule",
            *body_tex_lines,
            r"\bottomrule",
            tab_end,
            note_tex,
            r"\end{table}",
        ]
    return "\n".join(out)


def convert_markdown_to_latex(md_text: str) -> str:
    lines = md_text.splitlines()
    n = len(lines)
    i = 0

    # Parse title & metadata block (lines before ## 1. Abstract)
    title_line = ""
    meta_lines: list[str] = []
    while i < n and not lines[i].startswith("## 1. Abstract"):
        l = lines[i].strip()
        if l.startswith("# "):
            title_line = l[2:].strip()
        elif l and l != "---":
            meta_lines.append(l)
        i += 1

    tex_body: list[str] = []

    # Build Title & Author Header
    tex_body.append(r"\begin{center}")
    tex_body.append(r"{\LARGE\bfseries\color{NavyAccent} " + convert_inline(title_line) + r" \par}")
    tex_body.append(r"\vspace{10pt}")
    for ml in meta_lines:
        tex_body.append(r"{\small " + convert_inline(ml) + r" \par}\vspace{2pt}")
    tex_body.append(r"\end{center}")
    tex_body.append(r"\vspace{4pt}\hrule\vspace{10pt}")

    # State machine over rest of document
    in_itemize = False
    in_enumerate = False
    current_section = ""

    def close_lists() -> None:
        nonlocal in_itemize, in_enumerate
        if in_itemize:
            tex_body.append(r"\end{itemize}")
            in_itemize = False
        if in_enumerate:
            tex_body.append(r"\end{enumerate}")
            in_enumerate = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if stripped == "---" or stripped == "":
            close_lists()
            if stripped == "---":
                tex_body.append(r"\vspace{4pt}")
            i += 1
            continue

        # Headings
        if stripped.startswith("## "):
            close_lists()
            heading = stripped[3:].strip()
            current_section = heading
            if heading.startswith("17. References"):
                tex_body.append(r"\clearpage")
            tex_body.append(r"\section*{" + convert_inline(heading) + "}")
            tex_body.append(r"\addcontentsline{toc}{section}{" + convert_inline(heading) + "}")
            i += 1
            continue

        if stripped.startswith("### "):
            close_lists()
            subh = stripped[4:].strip()
            tex_body.append(r"\subsection*{" + convert_inline(subh) + "}")
            i += 1
            continue

        # Figures: ![Figure X. ...](path) followed by optional blank line and **Figure X.** caption
        fig_m = re.match(r"^!\[(Figure\s+(\d+)\.[^\]]*)\]\(([^)]+)\)$", stripped)
        if fig_m:
            close_lists()
            fig_num = int(fig_m.group(2))
            fig_path = fig_m.group(3).strip()
            # Look ahead for **Figure X.** caption
            j = i + 1
            while j < n and lines[j].strip() == "":
                j += 1
            cap_text = ""
            if j < n and re.match(rf"^\*\*Figure\s+{fig_num}\.\*\*", lines[j].strip()):
                cap_text = re.sub(rf"^\*\*Figure\s+{fig_num}\.\*\*\s*", "", lines[j].strip())
                i = j + 1
            else:
                cap_text = fig_m.group(1)
                i += 1

            tex_body.append(r"\begin{figure}[htbp]")
            tex_body.append(r"\centering")
            tex_body.append(r"\includegraphics[width=\textwidth,height=0.78\textheight,keepaspectratio]{" + fig_path + "}")
            tex_body.append(r"\vspace{5pt}")
            tex_body.append(r"\parbox{0.96\textwidth}{\small\textbf{Figure " + str(fig_num) + r".} " + convert_inline(cap_text) + "}")
            tex_body.append(r"\end{figure}")
            continue

        # Tables: **Table X.** Title followed by blank line and markdown pipe table
        tbl_m = re.match(r"^\*\*Table\s+(\d+)\.\*\*", stripped)
        if tbl_m:
            close_lists()
            tbl_num = int(tbl_m.group(1))
            j = i + 1
            while j < n and lines[j].strip() == "":
                j += 1
            if j < n and lines[j].strip().startswith("|"):
                t_lines = []
                while j < n and lines[j].strip().startswith("|"):
                    t_lines.append(lines[j])
                    j += 1
                # Optional *Note:* line immediately after table
                k = j
                while k < n and lines[k].strip() == "":
                    k += 1
                note_line = None
                if k < n and lines[k].strip().startswith("*Note:*"):
                    note_line = lines[k].strip()
                    i = k + 1
                else:
                    i = j
                tex_body.append(render_table(tbl_num, stripped, t_lines, note_line))
                continue

        # References section formatting (hanging indent per paragraph)
        if current_section.startswith("17. References"):
            close_lists()
            tex_body.append(r"{\setlength{\parindent}{0pt}\hangindent=1.5em\hangafter=1\small " + convert_inline(stripped) + r"\par}\vspace{4pt}")
            i += 1
            continue

        # Bullet lists (- ...) and sub-bullets (  - ...)
        if re.match(r"^\s*-\s+", line):
            if in_enumerate:
                tex_body.append(r"\end{enumerate}")
                in_enumerate = False
            if not in_itemize:
                tex_body.append(r"\begin{itemize}[leftmargin=1.5em,itemsep=3pt,topsep=4pt]")
                in_itemize = True
            item_text = re.sub(r"^\s*-\s+", "", line)
            # Collect continuation lines indented under same item (e.g. "  - *Operationalisation:* ...")
            while i + 1 < n and re.match(r"^\s{2,}-\s+", lines[i + 1]):
                i += 1
                sub_text = re.sub(r"^\s*-\s+", "", lines[i])
                item_text += r" \\ " + sub_text
            tex_body.append(r"\item " + convert_inline(item_text.strip()))
            i += 1
            continue

        # Numbered lists (1. ...)
        if re.match(r"^\d+\.\s+", stripped):
            if in_itemize:
                tex_body.append(r"\end{itemize}")
                in_itemize = False
            if not in_enumerate:
                tex_body.append(r"\begin{enumerate}[leftmargin=1.6em,itemsep=3pt,topsep=4pt]")
                in_enumerate = True
            item_text = re.sub(r"^\d+\.\s+", "", stripped)
            tex_body.append(r"\item " + convert_inline(item_text))
            i += 1
            continue

        # Regular paragraph (merge consecutive non-empty plain text lines if any)
        close_lists()
        para_lines = [stripped]
        while (
            i + 1 < n
            and lines[i + 1].strip() != ""
            and not lines[i + 1].strip().startswith(("#", "---", "![", "|", "**Table "))
            and not re.match(r"^\s*-\s+", lines[i + 1])
            and not re.match(r"^\d+\.\s+", lines[i + 1].strip())
        ):
            i += 1
            para_lines.append(lines[i].strip())

        para_text = " ".join(para_lines)
        # Abstract box styling for Section 1 paragraphs
        if current_section.startswith("1. Abstract"):
            tex_body.append(r"{\small\noindent " + convert_inline(para_text) + r"\par}\vspace{4pt}")
        elif current_section.startswith("2. Keywords"):
            tex_body.append(r"{\small\noindent\textbf{Keywords:} " + convert_inline(para_text) + r"\par}\vspace{6pt}")
        else:
            tex_body.append(convert_inline(para_text) + "\n")
        i += 1

    close_lists()

    # Remove redundant "## 2. Keywords" heading if Keywords label is already prepended
    body_str = "\n".join(tex_body)
    body_str = body_str.replace("\\section*{2. Keywords}\n\\addcontentsline{toc}{section}{2. Keywords}\n", "")

    preamble = r"""\documentclass[10.5pt,a4paper]{article}
\usepackage[a4paper,top=0.8in,bottom=0.8in,left=0.75in,right=0.75in]{geometry}
\usepackage{fontspec}
\usepackage{microtype}
\usepackage{setspace}
\setstretch{1.15}
\usepackage{xcolor}
\definecolor{NavyAccent}{HTML}{1F4E79}
\definecolor{SlateText}{HTML}{1E293B}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{tabularx}
\usepackage{array}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{R}[1]{>{\raggedleft\arraybackslash}p{#1}}
\renewcommand{\tabularxcolumn}[1]{>{\raggedright\arraybackslash}p{#1}}
\usepackage{caption}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage{xurl}
\usepackage[colorlinks=true,linkcolor=NavyAccent,urlcolor=NavyAccent,citecolor=NavyAccent,pdfborder={0 0 0}]{hyperref}

\titleformat{\section}{\large\bfseries\color{NavyAccent}}{}{0em}{}[\vspace{2pt}\hrule height 0.6pt]
\titlespacing*{\section}{0pt}{14pt}{6pt}
\titleformat{\subsection}{\normalsize\bfseries\color{SlateText}}{}{0em}{}
\titlespacing*{\subsection}{0pt}{10pt}{4pt}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\footnotesize\color{gray} Ethical AI in Software Production: Bangladesh Empirical Study}
\fancyhead[R]{\footnotesize\color{gray} Manuscript}
\fancyfoot[C]{\footnotesize\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0pt}

\setlength{\parskip}{4pt}
\setlength{\parindent}{0pt}

\begin{document}
\thispagestyle{plain}
"""
    return preamble + "\n" + body_str + "\n\\end{document}\n"


def main() -> None:
    md_path = ROOT / "Research_Paper.md"
    tex_dir = ROOT / "Manuscript_Assets"
    tex_dir.mkdir(parents=True, exist_ok=True)
    tex_path = tex_dir / "Research_Paper.tex"

    md_text = md_path.read_text(encoding="utf-8")
    tex_src = convert_markdown_to_latex(md_text)
    tex_path.write_text(tex_src, encoding="utf-8")

    xelatex = "/Library/TeX/texbin/xelatex"
    # Run twice for TOC/cross-references/longtable column alignment
    for run in (1, 2):
        res = subprocess.run(
            [xelatex, "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={tex_dir}", str(tex_path)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            print(res.stdout[-3000:])
            print(res.stderr[-1500:])
            raise RuntimeError(f"xelatex pass {run} failed with exit code {res.returncode}")

    built_pdf = tex_dir / "Research_Paper.pdf"
    target_pdf = ROOT / "Research_Paper.pdf"
    shutil.move(str(built_pdf), str(target_pdf))

    # Remove temporary LaTeX build artifacts in Manuscript_Assets
    for ext in (".aux", ".log", ".out", ".toc"):
        tmp = tex_dir / f"Research_Paper{ext}"
        if tmp.exists():
            tmp.unlink()

    print(f"Successfully compiled: {target_pdf} ({target_pdf.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
