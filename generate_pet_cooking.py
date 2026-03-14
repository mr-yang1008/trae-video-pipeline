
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
