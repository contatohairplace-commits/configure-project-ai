"""Seleciona seções Markdown de nível 2, sem rede nem escrita. Python 3.9+."""
import argparse
import re
import sys
import unicodedata
from pathlib import Path


def key(s):
    plain = unicodedata.normalize("NFKD", s.casefold())
    return " ".join("".join(c for c in plain if not unicodedata.combining(c)).split())


def sections(lines):
    fence = None
    for i, line in enumerate(lines):
        if fence:
            if re.fullmatch(r" {0,3}" + fence + r"[ \t]*", line):
                fence = None
            continue
        opening = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if opening:
            marker = opening[1]
            fence = re.escape(marker[0]) + "{%d,}" % len(marker)
            continue
        header = re.match(r"^ {0,3}(#{1,2})(?:[ \t]+(.*)|$)", line)
        if header:
            name = re.sub(r"[ \t]+#+[ \t]*$", "", header[2] or "").strip()
            yield i, name if header[1] == "##" else None


def select(lines, selectors):
    bounds = [*sections(lines), (len(lines), None)]
    index = [(a, b, title) for (a, title), (b, _) in zip(bounds, bounds[1:]) if title]
    if not index:
        raise ValueError("Nenhuma seção de nível 2. Consultar o arquivo pela estrutura real.")
    if not selectors:
        return "\n".join(f"{a+1}-{b} {name}" for a, b, name in index)
    wanted = set()
    for selector in selectors:
        term = key(selector)
        matches = [(a, b) for a, b, name in index if term and
                   re.match(re.escape(term) + r"(?!\w)", key(name))]
        if len(matches) != 1:
            raise ValueError(f"Seção {selector!r} com {len(matches)} correspondências. "
                             "Listar títulos sem seletores e usar um prefixo único.")
        wanted.add(matches[0])
    return "\n\n".join("\n".join(lines[a:b]).rstrip() for a, b in sorted(wanted))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("documento", type=Path, help="Markdown UTF-8 autorizado")
    parser.add_argument("secoes", nargs="*", help="Números ou inícios de títulos. Omitir para listar.")
    args = parser.parse_args()
    if args.documento.suffix.lower() not in (".md", ".markdown") or not args.documento.is_file():
        parser.error("Indique um arquivo Markdown existente.")
    try:
        lines = args.documento.read_text(encoding="utf-8-sig").splitlines()
        result = select(lines, args.secoes)
    except (OSError, UnicodeError, ValueError) as error:
        parser.error(str(error))
    sys.stdout.reconfigure(encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()
