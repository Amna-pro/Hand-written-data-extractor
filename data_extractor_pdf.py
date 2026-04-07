import base64
from mistralai.client import Mistral

API_KEY = "2CYF0nv8CVlmU7Th4lWHxsP8UgZbaJTE"

def encode_pdf(pdf_location):
    with open(pdf_location, "rb") as pdf_file:
        return base64.b64encode(pdf_file.read()).decode("utf-8")

with Mistral(api_key=API_KEY) as client:
    pdf_path = "1.pdf"
    base64_pdf = encode_pdf(pdf_path)
 
    ocr_response = client.ocr.process(
        model="mistral-ocr-latest",
        document={
            "type": "document_url",
            "document_url": f"data:application/pdf;base64,{base64_pdf}",
        },
    )

    # save ALL pages
    with open("output.txt", "w", encoding="utf-8") as f:
        for i, page in enumerate(ocr_response.pages, start=1):
            f.write(f"\n--- PAGE {i} ---\n\n")
            f.write(page.markdown)
            f.write("\n")

    # print ALL pages
    for i, page in enumerate(ocr_response.pages, start=1):
        print(f"\n--- PAGE {i} ---\n")
        print(page.markdown)