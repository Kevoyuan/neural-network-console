# Neural Network Console Web (Web版神经网络控制台)

这是 Neural Network Console 的 Web 应用程序版本。

##先决条件

- Python 3.6+
- Flask
- `sdeep_console_cli_util` (从源代码构建)
- 仓库根目录下的 `settings/` 目录

## 如何运行

1. 进入 `src/webapp` 目录：
   ```bash
   cd src/webapp
   ```

2. 运行应用程序：
   ```bash
   python3 app.py
   ```

3. 在浏览器中打开 `http://localhost:5000`。

## 功能

- **可视化网络编辑器**：使用拖放界面在浏览器中设计神经网络。组件是从 `settings/` 目录动态加载的。
- **上传**：上传现有的 `.sdcproj` 文件。
- **转换**：使用 `sdeep_console_cli_util` 将项目转换为 Python 代码。
- **训练**：生成训练脚本模板。
