# Book Video Creator - AI自动化读书短视频生成器

## 项目简介
Book Video Creator 是一个AI自动化读书短视频生成工具，基于Pixelle-Video和ComfyUI技术栈，一键生成读书解读、书单推荐、书籍种草类短视频。

## 功能特性
- 📚 自动提取书籍核心内容生成视频脚本
- 🎬 基于AI视频生成技术一键生成完整短视频
- 🎨 内置多种视频风格模板（书单、解读、种草等）
- ⚡ 高效批量处理，支持多本书籍同时生成
- 🔧 高度可配置的工作流，支持自定义模板

## 环境要求
- Python 3.8+
- ComfyUI 运行环境
- Pixelle-Video 模型
- 足够的GPU显存（推荐8GB+）

## 快速开始指南

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置环境
复制 `.env.example` 为 `.env`，并配置相关API密钥和路径：
```bash
cp .env.example .env
# 编辑 .env 文件，填入你的配置信息
```

### 3. 生成视频
```bash
python auto_book_video.py --book "书籍名称" --style "书单推荐"
```

## 使用示例

### 生成书单推荐视频
```bash
python auto_book_video.py --book "人类简史" --style "书单推荐" --output "output_videos/"
```

### 生成书籍解读视频
```bash
python auto_book_video.py --book "思考快与慢" --style "深度解读" --duration 120
```

## 工作流说明
1. **内容提取**：从书籍信息中提取核心观点、金句、作者介绍等内容
2. **脚本生成**：基于提取的内容生成适合短视频的分镜脚本
3. **视频生成**：调用ComfyUI + Pixelle-Video生成视频片段
4. **后期处理**：自动添加字幕、背景音乐、转场效果
5. **输出导出**：生成最终的MP4格式短视频

## 目录结构
```
book_video_creator/
├── SKILL.md              # 技能说明文档
├── WORKFLOW.md           # 详细工作流说明
├── auto_book_video.py    # 主程序入口
├── comfy_workflows/      # ComfyUI工作流文件
├── examples/             # 使用示例
├── output_videos/        # 视频输出目录（git忽略）
├── metadata/             # 元数据目录（git忽略）
└── README.md             # 本文件
```

## 许可证
Apache License 2.0 - 详见 LICENSE 文件
