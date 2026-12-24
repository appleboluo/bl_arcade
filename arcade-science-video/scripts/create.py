"""Create an independent editable episode. Never edit the installed skill."""
import argparse
from pathlib import Path
import shutil

def main():
    p = argparse.ArgumentParser(description="新建竖屏街机科普项目")
    p.add_argument("out", type=Path, help="尚不存在的项目目录")
    p.add_argument("--template", choices=["tunneling", "echo", "body"], required=True)
    p.add_argument("--no-music", action="store_true", help="只渲染动作音效")
    args = p.parse_args()
    source = Path(__file__).resolve().parents[1] / "assets"
    root = args.out.expanduser().resolve()
    if root.exists() or root.is_relative_to(source.parent):
        p.error("请选择技能目录外的新路径，已有项目不会被覆盖")
    root.mkdir(parents=True)
    code = root / "code"
    code.mkdir()
    for group in ("base", args.template):
        for file in (source / group).glob("*.py"):
            shutil.copyfile(file, code / file.name)
    if not args.no_music:
        shutil.copyfile(source / "arcade.wav", root / "arcade.wav")
    print(root)

if __name__ == "__main__":
    main()
