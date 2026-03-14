# 视频自动生成流水线

这是一个自动生成视频的流水线工具，它可以：
1. 从输入视频中提取帧
2. 自动生成描述提示词
3. 根据提示词生成新的图像
4. 将生成的图像合成为新视频

## 安装

```bash
# 克隆项目
cd /path/to/project

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install --upgrade pip
pip install opencv-python Pillow numpy torch torchvision diffusers transformers tqdm
```

## 使用方法

### 基本用法

```bash
python main.py input_video.mp4 output_video.mp4
```

### 高级选项

```bash
# 指定输出视频的FPS
python main.py input_video.mp4 output_video.mp4 --fps 30

# 指定生成的帧数
python main.py input_video.mp4 output_video.mp4 --num-frames 50
```

## 工作原理

1. **帧提取**：从输入视频中提取所有帧
2. **提示词生成**：使用BLIP模型分析参考帧，生成描述性提示词
3. **图像生成**：使用Stable Diffusion模型根据提示词生成新图像
4. **视频合成**：将生成的图像合成为新视频

## 示例

```bash
# 运行测试脚本
python test.py
```

这将创建一个测试视频并运行整个流水线。

## 注意事项

- 首次运行会下载模型，可能需要较长时间
- 生成视频的质量取决于输入视频的内容和生成的提示词
- 处理时间会根据视频长度和硬件性能而变化
