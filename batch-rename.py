#!/usr/bin/env python3
"""批量重命名：给文件夹里的文件加前缀并编号。

用法: python batch-rename.py <文件夹> <前缀>
例:   python batch-rename.py ./photos trip
      photo1.jpg -> trip-001.jpg
"""
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 3:
        print(__doc__)
        return
    folder, prefix = Path(sys.argv[1]), sys.argv[2]
    files = sorted(p for p in folder.iterdir() if p.is_file())
    for i, path in enumerate(files, 1):
        new = folder / f"{prefix}-{i:03d}{path.suffix.lower()}"
        if new.exists():
            print(f"跳过（已存在）: {new.name}")
            continue
        path.rename(new)
        print(f"{path.name} -> {new.name}")
    print(f"完成，共处理 {len(files)} 个文件")


if __name__ == "__main__":
    main()
