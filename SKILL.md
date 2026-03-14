# Trae Video Pipeline Skill

使用 Trae 制作的本地视频生成流水线，将视频转换为 AI 生成的图像并合成新视频。

## 功能

- **视频帧提取** - 从输入视频提取所有帧
- **AI 图像描述** - 使用 BLIP 模型生成图像描述提示词
- **图像生成** - 使用 Stable Diffusion 根据提示词生成新图像
- **视频合成** - 将生成的图像合成为新视频

## 配置

### 环境要求

- Python 3.9+
- 需要大内存（建议 16GB+）
- **推荐：需要 GPU 加速**（无 GPU 使用 CPU 非常慢）

### 安装依赖

项目已包含虚拟环境，位于：
```
~/Documents/trae_projects/liushuixian/video-pipeline/venv/
```

如需重新安装依赖：
```bash
cd ~/Documents/trae_projects/liushuixian/video-pipeline
python3 -m venv venv
source venv/bin/activate
pip install opencv-python Pillow numpy torch torchvision diffusers transformers tqdm
```

## 使用方法

### 命令行

```bash
# 激活虚拟环境
source ~/Documents/trae_projects/liushuixian/video-pipeline/venv/bin/activate

# 基本用法
python ~/Documents/trae_projects/liushuixian/video-pipeline/main.py input.mp4 output.mp4

# 指定帧数
python main.py input.mp4 output.mp4 --num-frames 30

# 指定 FPS
python main.py input.mp4 output.mp4 --fps 30
```

### 作为 Python 模块

```python
import sys
sys.path.insert(0, "~/Documents/trae_projects/liushuixian/video-pipeline")

from main import VideoPipeline

pipeline = VideoPipeline()
pipeline.run("input.mp4", "output.mp4", fps=24, num_frames=50)
```

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| input | 输入视频路径 | 必填 |
| output | 输出视频路径 | 必填 |
| --fps | 输出视频帧率 | 24 |
| --num-frames | 生成帧数（用于测试） | 与输入视频相同 |

## 注意事项

1. 首次运行会下载模型（约 4-5GB），需要较长时间
2. 无 GPU 时使用 CPU 处理，速度非常慢
3. 处理时间取决于视频长度和硬件性能
4. 内存需求较高，建议 16GB+ RAM

## 项目位置

- **项目路径**: `~/Documents/trae_projects/liushuixian/video-pipeline/`
- **虚拟环境**: `~/Documents/trae_projects/liushuixian/video-pipeline/venv/`
- **测试视频**: `~/Documents/trae_projects/liushuixian/video-pipeline/test_input.mp4`
