# Neural Network Console (神经网络控制台)

**[English](README.md)** | **[日本語](document/ja/README.md)**

## 概述

Neural Network Console 是一个用于设计、训练和评估神经网络的 GUI 应用程序。它是一个用于深度学习的集成开发环境，能够实现可视化的网络设计、通过神经架构搜索进行高效的试错，以及全面的模型管理。

![Neural Network Console 截图](images/screen-shot.png)

该工具特别适合那些想要了解深度学习的教育目的，以及开发用于嵌入式应用的小型神经网络。它允许用户在视觉上理解网络设计，同时支持通过 GPU 加速进行高速训练。

## 主要功能

### 可视化网络设计
- **拖放界面**：通过连接层来可视化地构建神经网络
- **实时网络可视化**：即时查看网络结构和统计信息
- **层属性编辑**：通过直观的界面配置层参数
- **网络统计**：监控计算复杂度和内存使用情况

### 多引擎支持
- **NNabla**：索尼为效率优化的深度学习框架
- **PyTorch**：具有广泛模型支持的流行研究框架
- **Transformers**：用于 NLP 和计算机视觉任务的预训练模型

### 训练和评估
- **本地训练**：支持 GPU 加速在本地机器上训练
- **实时监控**：通过学习曲线和指标跟踪训练进度
- **超参数管理**：配置优化器、学习率计划等
- **结构搜索**：自动神经架构搜索功能

### 数据管理
- **数据集集成**：支持 CSV、图像和音频数据集
- **数据预处理**：内置的数据准备和增强工具
- **格式支持**：支持多种格式的导入/导出（NNP、ONNX、TensorFlow）

## Web 应用程序 (跨平台)

我们现在提供可以在 Linux、macOS 和 Windows 上运行的 **Web 应用程序**版本。它将可视化编辑器带到了您的浏览器中。

### 功能
- **可视化网络编辑器**：使用拖放界面在浏览器中设计神经网络。
- **上传**：上传现有的 `.sdcproj` 文件。
- **转换**：将项目转换为 Python 代码。
- **训练**：生成训练脚本模板。

### 如何运行
1. 进入 `src/webapp` 目录：
   ```bash
   cd src/webapp
   ```
2. 运行应用程序：
   ```bash
   python3 app.py
   ```
3. 在浏览器中打开 `http://localhost:5000`。

## 系统要求 (Windows 桌面应用)

- **操作系统**：Windows 10 或更高版本（64位）
- **内存**：最低 8 GB RAM，推荐 16 GB
- **存储**：10 GB 可用空间
- **GPU**：支持 CUDA 的 NVIDIA GPU（可选，用于 GPU 加速）

## 安装 (Windows 桌面应用)

1. 从 [GitHub Releases](https://github.com/sony/neural-network-console/releases) 下载最新版本
2. 解压 7z 文件并将提取的 `neural_network_console` 文件夹复制到 C:\ 驱动器
3. 若要支持 GPU，请安装最新的 NVIDIA 驱动程序

**重要提示：**
- **推荐位置**：`C:\neural_network_console\`（确保无权限问题并获得最佳性能）
- **避免**：Program Files、系统目录或包含多字节字符（中文、日文、韩文）的路径
- 使用单独的文件夹存放不同版本以避免冲突

## 快速开始

有关综合教程，请访问我们的 [YouTube 频道](https://www.youtube.com/c/NeuralNetworkConsole) 获取分步视频指南。

1. **启动**：双击 `neural_network_console.exe`
2. **创建项目**：点击“+New Project (nnabla)”
3. **设计网络**：使用可视化编辑器构建您的神经网络
4. **准备数据**：加载您的数据集或使用提供的样本
5. **配置训练**：在 CONFIG 选项卡中设置训练参数
6. **训练**：点击训练按钮并监控进度
7. **评估**：在验证数据上测试您训练好的模型

## 文档

按 **F1** 键可在应用程序内直接访问内置帮助系统。

或者，您可以在安装文件夹中找到全面的 PDF 手册：
- 英文手册：`manual.pdf`
- 日文手册：`manual_ja.pdf`

源代码库中也提供了额外的文档：
- 英文文档：`document/en/`
- 日文文档：`document/ja/`

## 示例项目

安装包中包含各种示例项目以帮助您入门：

- **基础**：基本概念和简单网络
- **图像识别**：用于图像分类的 CNN 模型
- **图像生成**：用于图像合成的 GAN 和 VAE
- **自然语言处理**：文本分类和序列模型
- **目标检测**：YOLO 和其他检测架构
- **语义分割**：像素级分类模型
- **音频处理**：音频分类和处理

## 从源代码构建

如果您想从源代码构建 Neural Network Console，请参阅 [BUILD.md](BUILD.md) 了解详细的构建说明。

## 支持和资源

- **文档**：包含在安装包中，可通过 F1 键访问
- **示例项目**：针对各种用例的预配置示例
- **社区论坛**：与其他用户联系并分享知识
  - 英文：[Neural Network Console Users](https://groups.google.com/g/neural_network_console_users)
  - 日文：[Neural Network Console Users JP](https://groups.google.com/g/neural_network_console_users_jp)

## 许可证

本项目采用 Apache License 2.0 许可证。详情请参阅 [LICENSE](LICENSE) 文件。

---

Neural Network Console 为深度学习教育提供了一个易于访问的平台，允许您手动设计神经网络并直观地了解其内部运作。这种可视化方法使其成为学习深度学习基本概念和获得神经网络架构设计实践经验的理想选择。
