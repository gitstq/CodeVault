<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/Zero%20Dependencies-✓-brightgreen.svg" alt="Zero Dependencies">
</p>

<p align="center">
  <a href="#简体中文">简体中文</a> | 
  <a href="#繁體中文">繁體中文</a> | 
  <a href="#english">English</a>
</p>

---

<a name="简体中文"></a>
## 🎉 项目介绍

**CodeVault** 是一款**轻量级终端代码片段智能管理引擎**，专为开发者打造。它帮助你高效存储、搜索和管理常用代码片段，让你告别重复敲击相同代码的烦恼！🚀

### 💡 解决的痛点
- 🔍 **代码片段散落各处** - 统一管理所有代码片段
- ⏱️ **重复编写相同代码** - 一键复制，节省时间
- 🏷️ **分类混乱难找** - 标签系统+模糊搜索，快速定位
- 💾 **依赖复杂难安装** - 零依赖，纯Python实现

### ✨ 自研差异化亮点
- 🎯 **零依赖设计** - 仅使用Python标准库，无需安装任何第三方包
- 🔎 **智能模糊搜索** - 支持标题、代码、标签、描述多维度搜索
- 📊 **使用统计分析** - 追踪片段使用频率，智能推荐
- 🎨 **精美TUI界面** - 终端下的交互式管理界面
- 💾 **多格式导入导出** - 支持JSON、Markdown格式
- 🔐 **本地优先** - 数据完全存储在本地，保护隐私

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📝 **片段管理** | 添加、编辑、删除、收藏代码片段 |
| 🔍 **智能搜索** | 模糊匹配、标签筛选、语言过滤 |
| 🏷️ **标签系统** | 灵活的标签分类，支持多标签 |
| 📁 **文件夹组织** | 按项目或主题组织片段 |
| ⭐ **收藏功能** | 标记常用片段，快速访问 |
| 📊 **统计分析** | 使用次数、语言分布、标签统计 |
| 💾 **导入导出** | JSON/Markdown格式，数据迁移无忧 |
| 🔄 **自动备份** | 定期备份，数据安全有保障 |
| 🎨 **TUI界面** | 美观的终端交互界面 |
| 📋 **剪贴板集成** | 一键复制代码到剪贴板 |

---

## 🚀 快速开始

### 环境要求
- **Python 3.8+**
- 无需任何第三方依赖！

### 安装方式

**方式一：从源码安装（推荐）**
```bash
# 克隆仓库
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# 安装
pip install -e .
```

**方式二：直接使用**
```bash
# 克隆仓库
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# 直接运行
python -m codevault
```

### 启动方式

**启动交互式TUI界面：**
```bash
codevault
```

**命令行快速操作：**
```bash
# 添加片段
codevault add -t "异步HTTP请求" -l python -d "使用aiohttp发送异步请求" --tags "async,http"

# 列出所有片段
codevault list

# 搜索片段
codevault search "async"

# 复制片段到剪贴板
codevault copy <snippet_id>

# 查看统计
codevault stats
```

---

## 📖 详细使用指南

### 🎮 TUI交互界面

启动TUI后，你可以通过键盘操作：

| 按键 | 功能 |
|------|------|
| `l` | 列出所有片段 |
| `s` | 搜索片段 |
| `a` | 添加新片段 |
| `t` | 按标签浏览 |
| `f` | 查看收藏 |
| `i` | 导入/导出 |
| `x` | 查看统计 |
| `q` | 退出 |

### 📝 添加代码片段

**交互式添加：**
```bash
codevault add -t "Flask路由装饰器" -l python
# 然后粘贴代码，按Ctrl+D结束
```

**从文件导入：**
```bash
codevault add -t "我的工具函数" -l python -f utils.py
```

**直接指定代码：**
```bash
codevault add -t "打印Hello" -l python -c "print('Hello, World!')"
```

### 🔍 搜索与过滤

**基础搜索：**
```bash
codevault search "async"
```

**按语言过滤：**
```bash
codevault list -l python
```

**按标签过滤：**
```bash
codevault list -t async
```

**组合过滤：**
```bash
codevault search "http" -l python -t async
```

### 📋 复制到剪贴板

```bash
# 使用完整ID
codevault copy abc123def456

# 或使用部分ID（自动匹配）
codevault copy abc123
```

### ⭐ 收藏管理

```bash
# 添加/取消收藏
codevault fav <snippet_id>

# 查看所有收藏
# 在TUI中按 'f' 键
```

### 💾 导入导出

**导出为JSON：**
```bash
codevault export json -o my_snippets.json
```

**导出为Markdown：**
```bash
codevault export markdown -o snippets.md
```

**从JSON导入：**
```bash
codevault import my_snippets.json
```

### 🔄 备份管理

```bash
# 创建备份
codevault backup --create

# 列出备份
codevault backup --list

# 从备份恢复
codevault backup --restore <backup_file>

# 清理旧备份
codevault backup --cleanup
```

---

## 💡 设计思路与迭代规划

### 🏗️ 设计理念

CodeVault的设计遵循以下原则：

1. **零依赖优先** - 仅使用Python标准库，降低安装门槛
2. **本地优先** - 数据存储在本地，保护用户隐私
3. **简单易用** - 直观的CLI和TUI界面，上手即用
4. **可扩展** - 模块化设计，便于添加新功能

### 🛠️ 技术选型

| 组件 | 选择 | 原因 |
|------|------|------|
| 存储格式 | JSON | 人类可读，易于导入导出 |
| 搜索引擎 | 自研模糊匹配 | 零依赖，性能足够 |
| TUI框架 | 纯ANSI转义 | 无需第三方库 |
| 配置管理 | JSON文件 | 简单直观 |

### 📅 后续迭代计划

**v1.1.0（计划中）**
- [ ] AI智能推荐相关片段
- [ ] Git同步支持
- [ ] VS Code插件

**v1.2.0（计划中）**
- [ ] 团队协作功能
- [ ] Web界面
- [ ] 云端同步

---

## 📦 打包与部署指南

### 开发环境安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest tests/ -v

# 代码格式化
black codevault/
isort codevault/
```

### 构建发布包

```bash
# 安装构建工具
pip install build

# 构建
python -m build

# 生成的包在 dist/ 目录
```

### 发布到PyPI

```bash
# 安装twine
pip install twine

# 上传
twine upload dist/*
```

---

## 🤝 贡献指南

欢迎所有形式的贡献！请遵循以下步骤：

1. 🍴 Fork 本仓库
2. 🌿 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 💾 提交更改 (`git commit -m 'feat: 添加某个很棒的功能'`)
4. 📤 推送到分支 (`git push origin feature/AmazingFeature`)
5. 🎉 提交 Pull Request

### 提交规范

请使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` 修复bug
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

---

## 📄 开源协议说明

本项目采用 **MIT License** 开源协议。

```
MIT License

Copyright (c) 2026 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a name="繁體中文"></a>
## 🎉 專案介紹

**CodeVault** 是一款**輕量級終端程式碼片段智慧管理引擎**，專為開發者打造。它幫助你高效儲存、搜尋和管理常用程式碼片段，讓你告別重複敲擊相同程式碼的煩惱！🚀

### 💡 解決的痛點
- 🔍 **程式碼片段散落各處** - 統一管理所有程式碼片段
- ⏱️ **重複編寫相同程式碼** - 一鍵複製，節省時間
- 🏷️ **分類混亂難找** - 標籤系統+模糊搜尋，快速定位
- 💾 **依賴複雜難安裝** - 零依賴，純Python實現

### ✨ 自研差異化亮點
- 🎯 **零依賴設計** - 僅使用Python標準庫，無需安裝任何第三方套件
- 🔎 **智慧模糊搜尋** - 支援標題、程式碼、標籤、描述多維度搜尋
- 📊 **使用統計分析** - 追蹤片段使用頻率，智慧推薦
- 🎨 **精美TUI介面** - 終端下的互動式管理介面
- 💾 **多格式匯入匯出** - 支援JSON、Markdown格式
- 🔐 **本地優先** - 資料完全儲存在本地，保護隱私

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📝 **片段管理** | 新增、編輯、刪除、收藏程式碼片段 |
| 🔍 **智慧搜尋** | 模糊匹配、標籤篩選、語言過濾 |
| 🏷️ **標籤系統** | 靈活的標籤分類，支援多標籤 |
| 📁 **資料夾組織** | 按專案或主題組織片段 |
| ⭐ **收藏功能** | 標記常用片段，快速存取 |
| 📊 **統計分析** | 使用次數、語言分佈、標籤統計 |
| 💾 **匯入匯出** | JSON/Markdown格式，資料遷移無憂 |
| 🔄 **自動備份** | 定期備份，資料安全有保障 |
| 🎨 **TUI介面** | 美觀的終端互動介面 |
| 📋 **剪貼簿整合** | 一鍵複製程式碼到剪貼簿 |

---

## 🚀 快速開始

### 環境要求
- **Python 3.8+**
- 無需任何第三方依賴！

### 安裝方式

**方式一：從原始碼安裝（推薦）**
```bash
# 複製儲存庫
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# 安裝
pip install -e .
```

**方式二：直接使用**
```bash
# 複製儲存庫
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# 直接執行
python -m codevault
```

### 啟動方式

**啟動互動式TUI介面：**
```bash
codevault
```

**命令列快速操作：**
```bash
# 新增片段
codevault add -t "非同步HTTP請求" -l python -d "使用aiohttp發送非同步請求" --tags "async,http"

# 列出所有片段
codevault list

# 搜尋片段
codevault search "async"

# 複製片段到剪貼簿
codevault copy <snippet_id>

# 查看統計
codevault stats
```

---

## 📖 詳細使用指南

### 🎮 TUI互動介面

啟動TUI後，你可以透過鍵盤操作：

| 按鍵 | 功能 |
|------|------|
| `l` | 列出所有片段 |
| `s` | 搜尋片段 |
| `a` | 新增片段 |
| `t` | 按標籤瀏覽 |
| `f` | 查看收藏 |
| `i` | 匯入/匯出 |
| `x` | 查看統計 |
| `q` | 離開 |

### 📝 新增程式碼片段

**互動式新增：**
```bash
codevault add -t "Flask路由裝飾器" -l python
# 然後貼上程式碼，按Ctrl+D結束
```

**從檔案匯入：**
```bash
codevault add -t "我的工具函式" -l python -f utils.py
```

**直接指定程式碼：**
```bash
codevault add -t "列印Hello" -l python -c "print('Hello, World!')"
```

### 🔍 搜尋與過濾

**基礎搜尋：**
```bash
codevault search "async"
```

**按語言過濾：**
```bash
codevault list -l python
```

**按標籤過濾：**
```bash
codevault list -t async
```

**組合過濾：**
```bash
codevault search "http" -l python -t async
```

### 📋 複製到剪貼簿

```bash
# 使用完整ID
codevault copy abc123def456

# 或使用部分ID（自動匹配）
codevault copy abc123
```

### ⭐ 收藏管理

```bash
# 新增/取消收藏
codevault fav <snippet_id>

# 查看所有收藏
# 在TUI中按 'f' 鍵
```

### 💾 匯入匯出

**匯出為JSON：**
```bash
codevault export json -o my_snippets.json
```

**匯出為Markdown：**
```bash
codevault export markdown -o snippets.md
```

**從JSON匯入：**
```bash
codevault import my_snippets.json
```

### 🔄 備份管理

```bash
# 建立備份
codevault backup --create

# 列出備份
codevault backup --list

# 從備份還原
codevault backup --restore <backup_file>

# 清理舊備份
codevault backup --cleanup
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 設計理念

CodeVault的設計遵循以下原則：

1. **零依賴優先** - 僅使用Python標準庫，降低安裝門檻
2. **本地優先** - 資料儲存在本地，保護使用者隱私
3. **簡單易用** - 直觀的CLI和TUI介面，上手即用
4. **可擴展** - 模組化設計，便於新增功能

### 🛠️ 技術選型

| 元件 | 選擇 | 原因 |
|------|------|------|
| 儲存格式 | JSON | 人類可讀，易於匯入匯出 |
| 搜尋引擎 | 自研模糊匹配 | 零依賴，效能足夠 |
| TUI框架 | 純ANSI跳脫 | 無需第三方函式庫 |
| 設定管理 | JSON檔案 | 簡單直觀 |

### 📅 後續迭代計劃

**v1.1.0（計劃中）**
- [ ] AI智慧推薦相關片段
- [ ] Git同步支援
- [ ] VS Code外掛

**v1.2.0（計劃中）**
- [ ] 團隊協作功能
- [ ] Web介面
- [ ] 雲端同步

---

## 📦 打包與部署指南

### 開發環境安裝

```bash
# 複製儲存庫
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# 安裝開發依賴
pip install -e ".[dev]"

# 執行測試
pytest tests/ -v

# 程式碼格式化
black codevault/
isort codevault/
```

### 建構發布套件

```bash
# 安裝建構工具
pip install build

# 建構
python -m build

# 生成的套件在 dist/ 目錄
```

---

## 🤝 貢獻指南

歡迎所有形式的貢獻！請遵循以下步驟：

1. 🍴 Fork 本儲存庫
2. 🌿 建立特性分支 (`git checkout -b feature/AmazingFeature`)
3. 💾 提交變更 (`git commit -m 'feat: 新增某個很棒的功能'`)
4. 📤 推送到分支 (`git push origin feature/AmazingFeature`)
5. 🎉 提交 Pull Request

### 提交規範

請使用 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

- `feat:` 新功能
- `fix:` 修復bug
- `docs:` 文檔更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具相關

---

## 📄 開源協議说明

本專案採用 **MIT License** 開源協議。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a name="english"></a>
## 🎉 Introduction

**CodeVault** is a **lightweight terminal code snippet intelligent management engine** designed for developers. It helps you efficiently store, search, and manage commonly used code snippets, saying goodbye to the hassle of repeatedly typing the same code! 🚀

### 💡 Problems Solved
- 🔍 **Scattered code snippets** - Unified management of all code snippets
- ⏱️ **Repeatedly writing the same code** - One-click copy, save time
- 🏷️ **Messy categorization** - Tag system + fuzzy search, quick location
- 💾 **Complex dependencies** - Zero dependencies, pure Python implementation

### ✨ Self-Developed Highlights
- 🎯 **Zero Dependency Design** - Uses only Python standard library, no third-party packages needed
- 🔎 **Intelligent Fuzzy Search** - Multi-dimensional search across title, code, tags, description
- 📊 **Usage Statistics Analysis** - Track snippet usage frequency, intelligent recommendations
- 🎨 **Beautiful TUI Interface** - Interactive management interface in terminal
- 💾 **Multi-format Import/Export** - Supports JSON and Markdown formats
- 🔐 **Local-First** - Data stored entirely locally, protecting privacy

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📝 **Snippet Management** | Add, edit, delete, favorite code snippets |
| 🔍 **Intelligent Search** | Fuzzy matching, tag filtering, language filtering |
| 🏷️ **Tag System** | Flexible tag categorization, supports multiple tags |
| 📁 **Folder Organization** | Organize snippets by project or theme |
| ⭐ **Favorites** | Mark frequently used snippets for quick access |
| 📊 **Statistics Analysis** | Usage count, language distribution, tag statistics |
| 💾 **Import/Export** | JSON/Markdown formats, worry-free data migration |
| 🔄 **Auto Backup** | Regular backups, data security guaranteed |
| 🎨 **TUI Interface** | Beautiful terminal interactive interface |
| 📋 **Clipboard Integration** | One-click copy code to clipboard |

---

## 🚀 Quick Start

### Requirements
- **Python 3.8+**
- No third-party dependencies required!

### Installation

**Option 1: Install from source (Recommended)**
```bash
# Clone the repository
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# Install
pip install -e .
```

**Option 2: Use directly**
```bash
# Clone the repository
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# Run directly
python -m codevault
```

### Usage

**Launch interactive TUI interface:**
```bash
codevault
```

**Command line quick operations:**
```bash
# Add snippet
codevault add -t "Async HTTP Request" -l python -d "Send async request with aiohttp" --tags "async,http"

# List all snippets
codevault list

# Search snippets
codevault search "async"

# Copy snippet to clipboard
codevault copy <snippet_id>

# View statistics
codevault stats
```

---

## 📖 Detailed Usage Guide

### 🎮 TUI Interactive Interface

After launching TUI, you can operate with keyboard:

| Key | Function |
|-----|----------|
| `l` | List all snippets |
| `s` | Search snippets |
| `a` | Add new snippet |
| `t` | Browse by tags |
| `f` | View favorites |
| `i` | Import/Export |
| `x` | View statistics |
| `q` | Quit |

### 📝 Adding Code Snippets

**Interactive addition:**
```bash
codevault add -t "Flask Route Decorator" -l python
# Then paste the code, press Ctrl+D to finish
```

**Import from file:**
```bash
codevault add -t "My Utility Function" -l python -f utils.py
```

**Specify code directly:**
```bash
codevault add -t "Print Hello" -l python -c "print('Hello, World!')"
```

### 🔍 Search and Filter

**Basic search:**
```bash
codevault search "async"
```

**Filter by language:**
```bash
codevault list -l python
```

**Filter by tag:**
```bash
codevault list -t async
```

**Combined filtering:**
```bash
codevault search "http" -l python -t async
```

### 📋 Copy to Clipboard

```bash
# Use full ID
codevault copy abc123def456

# Or use partial ID (auto-matched)
codevault copy abc123
```

### ⭐ Favorites Management

```bash
# Add/remove favorite
codevault fav <snippet_id>

# View all favorites
# Press 'f' key in TUI
```

### 💾 Import/Export

**Export to JSON:**
```bash
codevault export json -o my_snippets.json
```

**Export to Markdown:**
```bash
codevault export markdown -o snippets.md
```

**Import from JSON:**
```bash
codevault import my_snippets.json
```

### 🔄 Backup Management

```bash
# Create backup
codevault backup --create

# List backups
codevault backup --list

# Restore from backup
codevault backup --restore <backup_file>

# Clean old backups
codevault backup --cleanup
```

---

## 💡 Design Philosophy and Roadmap

### 🏗️ Design Principles

CodeVault follows these principles:

1. **Zero Dependency First** - Uses only Python standard library, lowering installation barrier
2. **Local First** - Data stored locally, protecting user privacy
3. **Simple and Easy to Use** - Intuitive CLI and TUI interface, ready to use
4. **Extensible** - Modular design, easy to add new features

### 🛠️ Technology Choices

| Component | Choice | Reason |
|-----------|--------|--------|
| Storage Format | JSON | Human-readable, easy to import/export |
| Search Engine | Self-developed fuzzy matching | Zero dependency, sufficient performance |
| TUI Framework | Pure ANSI escape | No third-party library needed |
| Configuration Management | JSON files | Simple and intuitive |

### 📅 Future Roadmap

**v1.1.0 (Planned)**
- [ ] AI-powered intelligent snippet recommendations
- [ ] Git sync support
- [ ] VS Code extension

**v1.2.0 (Planned)**
- [ ] Team collaboration features
- [ ] Web interface
- [ ] Cloud sync

---

## 📦 Packaging and Deployment

### Development Environment Setup

```bash
# Clone the repository
git clone https://github.com/gitstq/CodeVault.git
cd CodeVault

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Code formatting
black codevault/
isort codevault/
```

### Build Distribution Package

```bash
# Install build tools
pip install build

# Build
python -m build

# Generated packages in dist/ directory
```

### Publish to PyPI

```bash
# Install twine
pip install twine

# Upload
twine upload dist/*
```

---

## 🤝 Contributing

All forms of contribution are welcome! Please follow these steps:

1. 🍴 Fork this repository
2. 🌿 Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit your changes (`git commit -m 'feat: Add some amazing feature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🎉 Submit a Pull Request

### Commit Convention

Please use [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related
- `chore:` Build/tool related

---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
