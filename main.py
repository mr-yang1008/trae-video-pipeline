import os
import cv2
import numpy as np
from PIL import Image
from diffusers import StableDiffusionPipeline
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch
from tqdm import tqdm

class VideoPipeline:
    def __init__(self):
        # 加载模型
        self.device = "cpu"  # 使用CPU以避免内存不足问题
        
        # 图像描述模型
        self.blip_processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        self.blip_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(self.device)
        
        # 图像生成模型
        self.sd_pipeline = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5").to(self.device)
    
    def extract_frames(self, video_path):
        """从视频中提取帧"""
        cap = cv2.VideoCapture(video_path)
        frames = []
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            # 转换为RGB格式
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frames.append(frame)
        
        cap.release()
        return frames
    
    def get_caption(self, image):
        """生成图像描述"""
        image = Image.fromarray(image)
        inputs = self.blip_processor(image, return_tensors="pt").to(self.device)
        out = self.blip_model.generate(**inputs)
        caption = self.blip_processor.decode(out[0], skip_special_tokens=True)
        return caption
    
    def generate_images(self, prompt, num_images=10):
        """根据提示词生成图像"""
        generated_images = []
        for _ in tqdm(range(num_images), desc="Generating images"):
            image = self.sd_pipeline(prompt).images[0]
            generated_images.append(np.array(image))
        return generated_images
    
    def create_video(self, images, output_path, fps=24):
        """将图像序列合成为视频"""
        height, width, _ = images[0].shape
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        for img in images:
            # 转换为BGR格式
            frame = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
            out.write(frame)
        
        out.release()
    
    def run(self, input_video, output_video, fps=24, num_frames=None):
        """运行整个流水线"""
        print("Step 1: Extracting frames from video...")
        frames = self.extract_frames(input_video)
        
        if not frames:
            print("Error: No frames extracted from video")
            return
        
        # 使用中间帧作为参考
        reference_frame = frames[len(frames) // 2]
        
        print("Step 2: Generating caption for reference frame...")
        caption = self.get_caption(reference_frame)
        print(f"Generated caption: {caption}")
        
        print("Step 3: Generating new images based on caption...")
        num_frames = num_frames if num_frames else len(frames)
        generated_images = self.generate_images(caption, num_images=num_frames)
        
        print("Step 4: Creating output video...")
        self.create_video(generated_images, output_video, fps=fps)
        
        print(f"Video pipeline completed! Output saved to {output_video}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Video generation pipeline")
    parser.add_argument("input", help="Input video path")
    parser.add_argument("output", help="Output video path")
    parser.add_argument("--fps", type=int, default=24, help="Output video FPS")
    parser.add_argument("--num-frames", type=int, default=None, help="Number of frames to generate (default: same as input)")
    
    args = parser.parse_args()
    
    pipeline = VideoPipeline()
    pipeline.run(args.input, args.output, args.fps, args.num_frames)