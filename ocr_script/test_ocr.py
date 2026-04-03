#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试 Windows WinRT OCR 是否能识别英文图片"""
import asyncio, sys
from pathlib import Path

async def test_ocr(image_path: str):
    from winsdk.windows.media.ocr import OcrEngine
    from winsdk.windows.globalization import Language
    from winsdk.windows.graphics.imaging import BitmapDecoder
    from winsdk.windows.storage import StorageFile
    from winsdk.windows.storage.streams import RandomAccessStream

    # 检查英文是否支持
    en_lang = Language("en-US")
    supported = OcrEngine.is_language_supported(en_lang)
    print(f"English OCR supported: {supported}")

    # 创建引擎
    engine = OcrEngine.try_create_from_language(en_lang)
    if engine is None:
        print("Failed to create OCR engine for en-US, trying user profile language...")
        engine = OcrEngine.try_create_from_user_profile_languages()
    
    if engine is None:
        print("ERROR: No OCR engine available")
        return

    print(f"OCR engine language: {engine.recognizer_language.language_tag}")

    # 读取图片
    file = await StorageFile.get_file_from_path_async(image_path)
    stream = await file.open_async(0)  # FileAccessMode.Read = 0
    decoder = await BitmapDecoder.create_async(stream)
    bitmap = await decoder.get_software_bitmap_async()

    # 识别
    result = await engine.recognize_async(bitmap)
    print(f"\n--- OCR Result ---")
    print(result.text)
    print(f"--- End ---")
    stream.close()


if __name__ == "__main__":
    # 测试第一张图片
    folder = r"c:\Users\20588\Desktop\work\SHL\SHL题目参考"
    import glob
    images = sorted(glob.glob(folder + r"\*.jpg") + glob.glob(folder + r"\*.png"))
    if images:
        print(f"Testing with: {Path(images[0]).name}")
        asyncio.run(test_ocr(images[0]))
    else:
        print("No images found!")
