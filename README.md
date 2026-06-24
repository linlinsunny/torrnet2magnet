# torrent2magnet

一个方便实用的 macOS 右键快捷动作（Quick Action），可将选中的 `.torrent` 种子文件批量转换为标准格式的磁力链接，并自动复制到系统剪贴板。

## ✨ 特性

- **标准干净格式**: 提取并生成最纯净的 `magnet:?xt=urn:btih:HASH`（40位大写哈希）。
- **批量转换**: 支持在 Finder 中选中多个种子文件一键进行批量转换。
- **快捷反馈**: 转换成功后自动将链接以换行符分隔放入剪贴板，并通过系统通知中心进行弹窗提醒。
- **原生集成**: 完美融入 macOS Finder 的右键菜单中的「快速操作」（Quick Actions）。
- **无第三方依赖**: 核心解析采用 Python 3 标准库，开箱即用。

---

## 📁 项目结构

- **`torrent_to_magnet.py`**: 核心种子解析脚本，负责解析 Bencode 格式并输出大写的 SHA-1 磁力 Hash。
- **`copy_magnet.sh`**: 快捷指令调用的包装 Shell 脚本，负责批量读取、调用 Python 脚本、调用 `pbcopy` 以及发送系统弹窗通知。
- **`转磁力.workflow`**: 预配置好的 Automator 快速操作包。

---

## 🚀 安装步骤

### 1. 下载脚本到本地
将此项目克隆或下载到您的本地目录。例如：
`~/Downloads/torrent`

### 2. 赋予脚本可执行权限
在终端中进入项目目录，运行以下命令：
```bash
chmod +x torrent_to_magnet.py copy_magnet.sh
```

### 3. 安装快速操作 (Quick Action)
* 方法一：直接双击项目中的 `转磁力.workflow` 进行自动安装。
* 方法二：手动将 `转磁力.workflow` 文件夹复制到 macOS 的服务目录下：
  ```bash
  cp -R 转磁力.workflow ~/Library/Services/
  ```

### 4. 配置脚本绝对路径
1. 打开 **Automator (自动操作)** 应用程序。
2. 导入或打开刚才安装的 `~/Library/Services/转磁力.workflow`。
3. 在右侧 **Run Shell Script (运行 Shell 脚本)** 的代码编辑框中，将执行路径修改为您本地 `copy_magnet.sh` 的**绝对路径**。例如：
   ```bash
   /Users/sunxiaojian/Downloads/torrent/copy_magnet.sh "$@"
   ```
4. 按下 `Cmd + S` 保存并关闭。

### 5. 在系统设置中启用快速操作
1. 打开 macOS 的 **系统设置 (System Settings)**。
2. 依次进入 **键盘 (Keyboard)** -> 点击右侧的 **键盘快捷键... (Keyboard Shortcuts...)**。
3. 在左侧面板选择 **服务 (Services)**，展开右侧的 **文件和文件夹 (Files and Folders)**。
4. 找到 **转磁力**，确保勾选了它。

---

## 💡 使用方法

在 Finder (访达) 中，右键点击一个或多个 `.torrent` 种子文件，选择 **快速操作 (Quick Actions) -> 转磁力**。

转换完成后，您将收到如下的系统通知：
> **已成功转换并复制了 X 个磁力链接到剪贴板！**

此时，您只需在目标位置按 `Cmd + V` 即可粘贴转换好的标准磁力链接。
