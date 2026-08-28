# ShortcutMgr 技术规格

## 技术栈
- Python 3.11
- customtkinter (UI)
- os, shutil (文件操作)

## 分类体系
8大分类 + 兜底"其他"
- 文档、图片、音频、视频、压缩、系统、网络、其他

## 核心模块
- `_scan_shortcuts`: 扫描桌面所有文件
- `_organize_all`: 一键整理所有文件
- `_organize_category`: 按分类整理
- `_restore_desktop`: 还原桌面
- `_delete_selected`: 删除选中

## 目录结构
```
Desktop_Organized/
├── 📁 文档/
├── 🖼️ 图片/
├── 🎵 音频/
├── ...
```
