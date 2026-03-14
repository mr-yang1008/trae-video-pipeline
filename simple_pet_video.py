import os
import cv2
import numpy as np
from PIL import Image
from diffusers import StableDiffusionPipeline
import torch
from tqdm import tqdm

device = 'cpu'
sd_pipeline = StableDiffusionPipeline.from_pretrained('runwayml/stable-diffusion-v1-5').to(device)

prompt = 'cute cat cooking in a kitchen, preparing food, wearing a chef hat, colorful, playful, 4k, high quality'
print(f'Using prompt: {prompt}')

generated_images = []
for i in tqdm(range(5), desc='Generating images'):
    image = sd_pipeline(prompt).images[0]
    generated_images.append(np.array(image))

height, width, _ = generated_images[0].shape
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
output_path = 'pet_cooking_output.mp4'
out = cv2.VideoWriter(output_path, fourcc, 10, (width, height))

for img in generated_images:
    frame = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    out.write(frame)

out.release()
print(f'Video saved to {output_path}')
print(f'File exists: {os.path.exists(output_path)}')
print(f'File size: {os.path.getsize(output_path)} bytes')