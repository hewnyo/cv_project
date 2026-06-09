from dotenv import load_dotenv
load_dotenv()

from vision_models import codex_helper

# ViperGPT 형식에 맞는 프롬프트
test_prompt = """
# You are given a Python API with these functions:
# find(image, object) -> list of bounding boxes
# count(image, object) -> int  
# verify(image, statement) -> bool
# crop(image, bbox) -> image

# Write a Python function to answer the question using the API above.
# Question: Is there a dog in the image?

def execute_command(image, my_fig, time_wait_between_lines, syntax):
"""

result = codex_helper([test_prompt])
print("생성된 코드:")
print(result[0])