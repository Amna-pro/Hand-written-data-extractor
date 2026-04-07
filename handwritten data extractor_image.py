
#API_KEY = "2CYF0nv8CVlmU7Th4lWHxsP8UgZbaJTE"


import base64
from mistralai.client import Mistral

API_KEY = "2CYF0nv8CVlmU7Th4lWHxsP8UgZbaJTE"

def encode_image(image_location):
    with open(image_location, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

with Mistral(api_key=API_KEY) as client:
    image_path = "1.png"
    base64_image = encode_image(image_path)
 
    ocr_response = client.ocr.process(
        model="mistral-ocr-latest",
        document={
            "type": "image_url",
            "image_url": f"data:image/png;base64,{base64_image}",
        },
    )

    print(ocr_response.pages[0].markdown)