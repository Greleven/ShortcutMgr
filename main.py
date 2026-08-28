"""
ShortcutMgr - 快捷方式管理器 v1.0
功能：管理桌面快捷方式，一键整理，分类管理
"""
import os
import sys
import shutil
import winreg
import customtkinter as ctk
from tkinter import filedialog, messagebox
from datetime import datetime
import threading

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ShortcutMgr(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ShortcutMgr - 快捷方式管理器 v1.0")
        self.geometry("750x580")
        self.output_dir = os.path.join(os.path.expanduser("~"), "Desktop")
        self.organized_dir = os.path.join(os.path.expanduser("~"), "Desktop_Organized")
        os.makedirs(self.organized_dir, exist_ok=True)
        self.shortcuts = []
        self.categories = {
            "📁 文档": [".doc", ".docx", ".pdf", ".txt", ".xls", ".xlsx", ".ppt", ".pptx", ".odt"],
            "🖼️ 图片": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
            "🎵 音频": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
            "🎬 视频": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
            "📦 压缩": [".zip", ".rar", ".7z", ".tar", ".gz"],
            "⚙️ 系统": [".exe", ".msi", ".bat", ".cmd", ".ps1"],
            "🌐 网络": [".url", ".html", ".htm", ".xml"],
            "💾 其他": []
        }
        self._build_ui()
        self._scan_shortcuts()

    def _build_ui(self):
        title = ctk.CTkLabel(self, text="🗂️ ShortcutMgr 快捷方式管理器", font=ctk.CTkFont(size=22, weight="bold"))
        title.pack(pady=(15, 5))
        ctk.CTkLabel(self, text="整理桌面快捷方式 · 分类管理 · 一键归类", text_color="gray").pack(pady=(0, 10))

        # 工具栏
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(pady=5)
        ctk.CTkButton(toolbar, text="🔍 刷新", command=self._scan_shortcuts, width=90).pack(side="left", padx=4)
        ctk.CTkButton(toolbar, text="🚀 一键整理", command=self._organize_all, width=120, fg_color="#e74c3c").pack(side="left", padx=4)
        ctk.CTkButton(toolbar, text="📋 还原桌面", command=self._restore_desktop, width=120, fg_color="#27ae60").pack(side="left", padx=4)
        ctk.CTkButton(toolbar, text="🗑️ 删除选中", command=self._delete_selected, width=100, fg_color="#c0392b").pack(side="left", padx=4)

        # 主区域：左侧列表 + 右侧分类
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=15, pady=5)

        # 左侧：快捷方式列表
        left = ctk.CTkFrame(main, width=380)
        left.pack(side="left", fill="both", expand=True, padx=(0, 8))
        ctk.CTkLabel(left, text=f"📁 桌面快捷方式 ({len(self.shortcuts)}个)", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=8, pady=(5, 3))
        self.list_frame = ctk.CTkScrollableFrame(left, height=380, fg_color="#1a1a1a")
        self.list_frame.pack(fill="both", expand=True, padx=5, pady=3)
        self.check_vars = {}

        # 右侧：分类统计
        right = ctk.CTkFrame(main, width=240)
        right.pack(side="right", fill="both", padx=(8, 0))
        ctk.CTkLabel(right, text="📊 分类统计", font=ctk.CTkFont(weight="bold")).pack(pady=(5, 5))
        self.cat_labels = {}
        for cat, exts in self.categories.items():
            row = ctk.CTkFrame(right, fg_color="transparent")
            row.pack(fill="x", padx=10, pady=2)
            lbl = ctk.CTkLabel(row, text=f"{cat}: 0", anchor="w", font=ctk.CTkFont(size=13))
            lbl.pack(side="left")
            self.cat_labels[cat] = lbl
            btn = ctk.CTkButton(row, text="整理", width=50, height=22, fg_color="#3498db", command=lambda c=cat: self._organize_category(c))
            btn.pack(side="right")

        # 状态栏
        self.status_label = ctk.CTkLabel(self, text="就绪", text_color="gray", font=ctk.CTkFont(size=12))
        self.status_label.pack(pady=3)

    def _scan_shortcuts(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()
        self.shortcuts = []
        self.check_vars = {}
        desktop = self.output_dir
        if os.path.exists(desktop):
            for f in os.listdir(desktop):
                if f.endswith(('.lnk', '.url')) or os.path.isfile(os.path.join(desktop, f)):
                    self.shortcuts.append((f, os.path.join(desktop, f)))
        for name, path in self.shortcuts:
            row = ctk.CTkFrame(self.list_frame, fg_color="#252525", corner_radius=5)
            row.pack(fill="x", pady=2, padx=2)
            var = ctk.BooleanVar(value=False)
            self.check_vars[name] = var
            ctk.CTkCheckBox(row, variable=var, width=30).pack(side="left", padx=5)
            icon = self._get_icon(name)
            ctk.CTkLabel(row, text=f"{icon} {name}", anchor="w", font=ctk.CTkFont(size=12)).pack(side="left", fill="x", expand=True, padx=5)
        self._update_stats()
        self.status_label.configure(text=f"已扫描到 {len(self.shortcuts)} 个快捷方式")

    def _get_icon(self, name):
        ext = os.path.splitext(name)[1].lower()
        icons = {".doc": "📝", ".docx": "📝", ".pdf": "📕", ".txt": "📄", ".xls": "📊", ".xlsx": "📊",
                 ".ppt": "📙", ".pptx": "📙", ".jpg": "🖼️", ".png": "🖼️", ".gif": "🖼️",
                 ".mp3": "🎵", ".mp4": "🎬", ".avi": "🎬", ".zip": "📦", ".rar": "📦",
                 ".exe": "⚙️", ".lnk": "🔗", ".url": "🌐", ".html": "🌐"}
        return icons.get(ext, "📄")

    def _update_stats(self):
        counts = {cat: 0 for cat in self.categories}
        for name, path in self.shortcuts:
            ext = os.path.splitext(name)[1].lower()
            categorized = False
            for cat, exts in list(self.categories.items())[:-1]:
                if ext in exts:
                    counts[cat] += 1
                    categorized = True
                    break
            if not categorized:
                counts["💾 其他"] += 1
        for cat, cnt in counts.items():
            self.cat_labels[cat].configure(text=f"{cat}: {cnt}")

    def _organize_all(self):
        if not self.shortcuts:
            messagebox.showinfo("无文件", "桌面没有快捷方式")
            return
        threading.Thread(target=self._organize_thread, daemon=True).start()

    def _organize_thread(self):
        for widget in self.list_frame.winfo_children():
            widget.configure(fg_color="#1a3a1a")
        self.status_label.configure(text="正在整理...", text_color="#f39c12")
        moved = 0
        for name, path in self.shortcuts:
            ext = os.path.splitext(name)[1].lower()
            target_cat = None
            for cat, exts in list(self.categories.items())[:-1]:
                if ext in exts:
                    target_cat = cat
                    break
            if target_cat is None:
                target_cat = "💾 其他"
            cat_folder = os.path.join(self.organized_dir, target_cat)
            os.makedirs(cat_folder, exist_ok=True)
            dest = os.path.join(cat_folder, name)
            try:
                if os.path.exists(dest):
                    base, ext = os.path.splitext(name)
                    dest = os.path.join(cat_folder, f"{base}_{datetime.now().strftime('%H%M%S')}{ext}")
                shutil.move(path, dest)
                moved += 1
            except Exception as e:
                print(f"Error moving {name}: {e}")
        self.status_label.configure(text=f"✅ 已整理 {moved} 个文件到 Desktop_Organized", text_color="#27ae60")
        self.after(100, self._scan_shortcuts)

    def _organize_category(self, category):
        exts = self.categories.get(category, [])
        to_move = [(n, p) for n, p in self.shortcuts if os.path.splitext(n)[1].lower() in exts]
        if not to_move:
            messagebox.showinfo("无文件", f"没有找到{category}类型的文件")
            return
        cat_folder = os.path.join(self.organized_dir, category)
        os.makedirs(cat_folder, exist_ok=True)
        for name, path in to_move:
            dest = os.path.join(cat_folder, name)
            if os.path.exists(dest):
                base, ext = os.path.splitext(name)
                dest = os.path.join(cat_folder, f"{base}_{datetime.now().strftime('%H%M%S')}{ext}")
            try:
                shutil.move(path, dest)
            except:
                pass
        self.status_label.configure(text=f"✅ {category} 已整理 {len(to_move)} 个文件", text_color="#27ae60")
        self.after(100, self._scan_shortcuts)

    def _restore_desktop(self):
        if not os.path.exists(self.organized_dir):
            return
        restored = 0
        for cat_folder in os.listdir(self.organized_dir):
            cat_path = os.path.join(self.organized_dir, cat_folder)
            if os.path.isdir(cat_path):
                for f in os.listdir(cat_path):
                    src = os.path.join(cat_path, f)
                    dest = os.path.join(self.output_dir, f)
                    try:
                        if os.path.exists(dest):
                            base, ext = os.path.splitext(f)
                            dest = os.path.join(self.output_dir, f"{base}_restored{ext}")
                        shutil.move(src, dest)
                        restored += 1
                    except:
                        pass
        self.status_label.configure(text=f"✅ 已还原 {restored} 个文件到桌面", text_color="#27ae60")
        self.after(100, self._scan_shortcuts)

    def _delete_selected(self):
        selected = [name for name, var in self.check_vars.items() if var.get()]
        if not selected:
            messagebox.showwarning("未选择", "请先勾选要删除的文件")
            return
        if messagebox.askyesno("确认删除", f"确定删除 {len(selected)} 个选中项?"):
            for name in selected:
                path = os.path.join(self.output_dir, name)
                try:
                    os.remove(path)
                except:
                    pass
            self.status_label.configure(text=f"✅ 已删除 {len(selected)} 个文件", text_color="#e74c3c")
            self.after(100, self._scan_shortcuts)

if __name__ == "__main__":
    app = ShortcutMgr()
    app.mainloop()
