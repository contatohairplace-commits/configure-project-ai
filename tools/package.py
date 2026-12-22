"""Empacota a skill e a licença. Usa somente a biblioteca padrão do Python 3.9+."""
import argparse
import io
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
src = root / "skills" / "configure-project-ai"
dest = root / "dist" / "configure-project-ai.zip"


def build():
    files = {"LICENSE": root / "LICENSE", "SKILL.md": src / "SKILL.md"}
    for folder, ext in [("assets", "*.md"), ("references", "*.md"), ("scripts", "*.py")]:
        for path in (src / folder).glob(ext):
            if not path.name.startswith("."):
                files[path.relative_to(src).as_posix()] = path
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as archive:
        for name, path in sorted(files.items()):
            if path.is_symlink() or not path.resolve().is_relative_to(root):
                raise ValueError(name)
            info = zipfile.ZipInfo(src.name + "/" + name, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes().replace(b"\r\n", b"\n"), zipfile.ZIP_DEFLATED)
    return buf.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Conferir o conteúdo sem gravar")
    args = parser.parse_args()
    data = build()
    if args.check:
        with zipfile.ZipFile(io.BytesIO(data)) as expected, zipfile.ZipFile(dest) as actual:
            if sorted(actual.namelist()) != sorted(expected.namelist()) or any(
                actual.read(key) != expected.read(key) for key in expected.namelist()
            ):
                raise SystemExit("O ZIP diverge dos arquivos atuais.")
        print("ZIP conferido.")
    else:
        dest.parent.mkdir(exist_ok=True)
        dest.write_bytes(data)
        print(dest.name)
