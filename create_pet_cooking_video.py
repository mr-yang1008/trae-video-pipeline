import cv2
import numpy as np

# 创建宠物做饭的参考视频
def create_pet_cooking_video(output_path, duration=3, fps=10):
    """创建一个宠物做饭的参考视频"""
    width, height = 320, 240
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    # 生成宠物做饭的场景
    for i in range(duration * fps):
        # 创建一个简单的厨房背景
        frame = np.ones((height, width, 3), dtype=np.uint8) * 240  # 浅灰色背景
        
        # 绘制厨房台面
        cv2.rectangle(frame, (50, 150), (270, 240), (200, 180, 150), -1)
        
        # 绘制炉灶
        cv2.rectangle(frame, (80, 180), (120, 200), (150, 150, 150), -1)
        
        # 绘制锅
        cv2.circle(frame, (100, 170), 20, (100, 100, 100), -1)
        
        # 绘制宠物（小猫）
        # 头部
        cv2.circle(frame, (200, 140), 30, (255, 165, 0), -1)  # 橙色
        # 眼睛
        cv2.circle(frame, (190, 130), 5, (0, 0, 0), -1)
        cv2.circle(frame, (210, 130), 5, (0, 0, 0), -1)
        # 鼻子
        cv2.circle(frame, (200, 145), 3, (0, 0, 0), -1)
        # 嘴巴
        cv2.line(frame, (195, 155), (205, 155), (0, 0, 0), 2)
        # 耳朵
        # 第一个耳朵
        ear1 = np.array([[180, 110], [170, 130], [190, 130]], np.int32)
        cv2.fillPoly(frame, [ear1], (255, 165, 0))
        # 第二个耳朵
        ear2 = np.array([[220, 110], [210, 130], [230, 130]], np.int32)
        cv2.fillPoly(frame, [ear2], (255, 165, 0))
        # 身体
        cv2.ellipse(frame, (200, 180), (30, 20), 0, 0, 360, (255, 165, 0), -1)
        # 爪子
        cv2.circle(frame, (180, 190), 5, (255, 165, 0), -1)
        cv2.circle(frame, (220, 190), 5, (255, 165, 0), -1)
        
        # 绘制锅铲
        cv2.line(frame, (210, 160), (150, 150), (100, 100, 100), 3)
        cv2.circle(frame, (150, 150), 5, (100, 100, 100), -1)
        
        # 添加一些食物效果
        if i % 2 == 0:
            # 蒸汽效果
            cv2.circle(frame, (100, 150), 10, (255, 255, 255), 2)
            cv2.circle(frame, (105, 140), 8, (255, 255, 255), 2)
            cv2.circle(frame, (95, 135), 6, (255, 255, 255), 2)
        
        out.write(frame)
    
    out.release()
    print(f"Pet cooking reference video created: {output_path}")

if __name__ == "__main__":
    # 创建宠物做饭参考视频
    pet_video = "pet_cooking_input.mp4"
    create_pet_cooking_video(pet_video)
    
    # 运行流水线生成新视频
    output_video = "pet_cooking_output.mp4"
    # 创建一个专门的宠物做饭视频生成脚本
    with open("generate_pet_cooking.py", "w") as f:
        f.write('''
import os
import cv2
import numpy as np
from PIL import Image
from diffusers import StableDiffusionPipeline
import torch
from tqdm import tqdm

class PetCookingPipeline:
    def __init__(self):
        self.device = "cpu"
        self.sd_pipeline = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5").to(self.device)
    
    def generate_images(self, prompt, num_images=10):
        generated_images = []
        for _ in tqdm(range(num_images), desc="Generating images"):
            image = self.sd_pipeline(prompt).images[0]
            generated_images.append(np.array(image))
        return generated_images
    
    def create_video(self, images, output_path, fps=24):
        height, width, _ = images[0].shape
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        for img in images:
            frame = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
            out.write(frame)
        
        out.release()
    
    def run(self, output_video, fps=10, num_frames=30):
        # 直接使用宠物做饭的提示词
        prompt = "cute cat cooking in a kitchen, preparing food, wearing a chef hat, colorful, playful, 4k, high quality"
        print(f"Using prompt: {prompt}")
        
        print("Generating pet cooking images...")
        generated_images = self.generate_images(prompt, num_images=num_frames)
        
        print("Creating output video...")
        self.create_video(generated_images, output_video, fps=fps)
        
        print(f"Pet cooking video completed! Output saved to {output_video}")

if __name__ == "__main__":
    pipeline = PetCookingPipeline()
    pipeline.run("pet_cooking_output.mp4", fps=10, num_frames=30)
''')
    
    import os
    os.system(f"python generate_pet_cooking.py")
    
    print(f"Pet cooking video generation completed! Output: {output_video}")