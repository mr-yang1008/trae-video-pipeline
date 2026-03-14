import os
import cv2
import numpy as np

# 创建一个简单的测试视频
def create_test_video(output_path, duration=1, fps=10):
    """创建一个简单的测试视频"""
    width, height = 320, 240
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    # 创建一个简单的渐变视频
    for i in range(duration * fps):
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        # 水平渐变
        for x in range(width):
            frame[:, x, 0] = int(255 * x / width)  # R通道
            frame[:, x, 1] = int(255 * (1 - x / width))  # G通道
            frame[:, x, 2] = 128  # B通道
        out.write(frame)
    
    out.release()
    print(f"Test video created: {output_path}")

if __name__ == "__main__":
    # 创建测试视频
    test_video = "test_input.mp4"
    create_test_video(test_video)
    
    # 运行流水线
    output_video = "test_output.mp4"
    os.system(f"python main.py {test_video} {output_video}")
    
    print(f"Test completed! Output video: {output_video}")