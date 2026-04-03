#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SHL题目图片OCR批量提取脚本
使用 Windows 原生 WinRT OCR 引擎（免费、离线、无需API Key）
识别图片中的英文题目内容，并保存为 Markdown 文件

运行方式: D:\ProgramData\anaconda3\python.exe extract_text.py
"""

import asyncio
import glob
import os
import re
from pathlib import Path

FOLDER_PATH = r"..\images"
OUTPUT_MD   = os.path.join(FOLDER_PATH, "SHL题目识别结果.md")


async def ocr_image(image_path: str, engine) -> str:
    """使用 WinRT OCR 识别单张图片，返回识别文本"""
    from winsdk.windows.graphics.imaging import BitmapDecoder
    from winsdk.windows.storage import StorageFile

    file    = await StorageFile.get_file_from_path_async(image_path)
    stream  = await file.open_async(0)          # FileAccessMode.Read
    decoder = await BitmapDecoder.create_async(stream)
    bitmap  = await decoder.get_software_bitmap_async()
    result  = await engine.recognize_async(bitmap)
    stream.close()
    return result.text or ""


def clean_text(raw: str) -> str:
    """简单清洗：去除多余空行、规范化空白"""
    lines = raw.splitlines()
    cleaned = []
    for line in lines:
        line = line.strip()
        if line:
            cleaned.append(line)
    return "\n".join(cleaned)


def collect_images(folder: str):
    """按文件名排序收集 jpg/png 图片"""
    imgs = []
    for pat in ("*.jpg", "*.jpeg", "*.png", "*.JPG", "*.JPEG", "*.PNG"):
        imgs.extend(glob.glob(os.path.join(folder, pat)))
    # 去重 + 排序（jpg 在前，截图 png 在后）
    return sorted(set(imgs))


async def main():
    from winsdk.windows.media.ocr import OcrEngine
    from winsdk.windows.globalization import Language

    # 建立 OCR 引擎（优先英文）
    engine = OcrEngine.try_create_from_language(Language("en-US"))
    if engine is None:
        engine = OcrEngine.try_create_from_user_profile_languages()
    if engine is None:
        raise RuntimeError("无法创建 OCR 引擎，请确认系统已安装英语语言包")

    print(f"OCR 引擎语言: {engine.recognizer_language.language_tag}")

    images  = collect_images(FOLDER_PATH)
    total   = len(images)
    print(f"共找到 {total} 张图片，开始识别...\n")

    results = []   # [(stem, filename, text)]
    failed  = []   # [(filename, error)]

    for idx, img_path in enumerate(images, 1):
        filename = os.path.basename(img_path)
        stem     = Path(img_path).stem
        print(f"[{idx:2d}/{total}] {filename}")
        try:
            raw  = await ocr_image(img_path, engine)
            text = clean_text(raw)
            results.append((stem, filename, text))
            preview = text[:80].replace("\n", " ")
            print(f"        -> {len(text)} 字符  |  {preview}...")
        except Exception as e:
            failed.append((filename, str(e)))
            print(f"        -> 失败: {e}")

    # -------- 写 Markdown --------
    print(f"\n写入结果到: {OUTPUT_MD}")
    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write("# SHL 题目识别结果\n\n")
        f.write(f"> 共识别 **{len(results)}** 张图片，失败 **{len(failed)}** 张\n\n")
        f.write("---\n\n")

        for stem, filename, text in results:
            # 文件名即题目名称（去掉非法字符）
            title = re.sub(r'[<>:"/\\|?*]', "", stem).strip()
            f.write(f"## {title}\n\n")
            f.write(f"> 来源: `{filename}`\n\n")
            # 尝试自动包裹代码块（如果有大量缩进或关键字，包为 code block）
            code_keywords = ("def ", "class ", "int ", "void ", "return ", "for ", "while ",
                             "if ", "else:", "import ", "public ", "private ", "function ")
            lines = text.splitlines()
            in_code = any(
                any(line.lstrip().startswith(kw) for kw in code_keywords)
                for line in lines
            )
            if in_code:
                f.write("```\n")
                f.write(text)
                f.write("\n```\n\n")
            else:
                f.write(text)
                f.write("\n\n")
            f.write("---\n\n")

        if failed:
            f.write("## 识别失败列表\n\n")
            for fname, err in failed:
                f.write(f"- `{fname}`: {err}\n")
            f.write("\n")

    print(f"\n完成！")
    print(f"  成功: {len(results)} 张")
    print(f"  失败: {len(failed)} 张")
    print(f"  输出: {OUTPUT_MD}")


if __name__ == "__main__":
    asyncio.run(main())
