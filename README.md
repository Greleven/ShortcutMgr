# ShortcutMgr - 快捷方式管理器

![Version](https://img.shields.io/badge/version-1.0-blue)
![Platform](https://img.shields.io/badge/platform-Windows-green)

## 功能特性

- 🗂️ **一键整理** - 自动将桌面文件分类整理
- 📊 **分类统计** - 8大类别实时统计
- 🔍 **快速扫描** - 实时扫描桌面快捷方式
- ↩️ **一键还原** - 将整理的文件还原到桌面
- 🗑️ **批量删除** - 勾选后批量删除不需要的文件
- 📁 **智能分类** - 按文件类型自动归类

## 分类规则

| 分类 | 文件类型 |
|------|---------|
| 📁 文档 | .doc, .docx, .pdf, .txt, .xls, .xlsx, .ppt, .pptx |
| 🖼️ 图片 | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp |
| 🎵 音频 | .mp3, .wav, .flac, .aac, .ogg, .m4a |
| 🎬 视频 | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm |
| 📦 压缩 | .zip, .rar, .7z, .tar, .gz |
| ⚙️ 系统 | .exe, .msi, .bat, .cmd, .ps1 |
| 🌐 网络 | .url, .html, .htm, .xml |
| 💾 其他 | 其他所有文件类型 |

## 安装依赖

```bash
pip install customtkinter
pip install pyinstaller
```

## 运行

```bash
python main.py
```

## 打包为exe

```bash
pyinstaller --noconsole --one-file --name ShortcutMgr main.py
```

## 使用方法

1. **一键整理**: 点击"一键整理"，所有文件自动按类型归类到 `Desktop_Organized` 文件夹
2. **分类整理**: 在右侧点击某分类的"整理"按钮，只整理该类型文件
3. **还原桌面**: 点击"还原桌面"，将整理的文件移回桌面
4. **删除文件**: 勾选要删除的文件，点击"删除选中"

## 整理目录

`C:\Users\<用户名>\Desktop_Organized\<分类>\`
