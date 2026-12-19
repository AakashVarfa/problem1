import requests
import json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor


# Generate presentation content using AI
def generate_content(topic, slide_count):

    prompt = f"""
    Create a PowerPoint presentation on {topic}
    with exactly {slide_count} slides.

    Each slide should contain:
    - A short title
    - 4 informative bullet points

    Return only valid JSON in this format:

    {{
        "slides": [
            {{
                "title": "Introduction",
                "points": [
                    "Point 1",
                    "Point 2",
                    "Point 3",
                    "Point 4"
                ]
            }}
        ]
    }}
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=300
    )

    response.raise_for_status()

    result = response.json()["response"]

    return json.loads(result)["slides"]


# Create PowerPoint presentation
def create_presentation(topic, slides):

    prs = Presentation()

    # Widescreen slide size
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # Title slide
    slide = prs.slides.add_slide(prs.slide_layouts[0])

    slide.shapes.title.text = topic

    slide.placeholders[1].text = (
        "AI Generated Presentation"
    )

    # Generate content slides
    for item in slides:

        slide = prs.slides.add_slide(
            prs.slide_layouts[1]
        )

        title = slide.shapes.title
        title.text = item["title"]

        title.text_frame.paragraphs[0].font.size = Pt(32)
        title.text_frame.paragraphs[0].font.color.rgb = (
            RGBColor(0, 51, 102)
        )

        content = slide.placeholders[1].text_frame
        content.clear()

        for i, point in enumerate(item["points"]):

            if i == 0:
                p = content.paragraphs[0]
            else:
                p = content.add_paragraph()

            p.text = point
            p.level = 0
            p.font.size = Pt(24)

    # Save presentation
    filename = "AI_Generated_Presentation.pptx"

    prs.save(filename)

    print("\nPowerPoint generated successfully!")
    print("File name:", filename)


# Main function
if __name__ == "__main__":

    topic = input("Enter presentation topic: ")

    slide_count = int(
        input("Enter number of content slides: ")
    )

    try:
        print("\nGenerating presentation using AI...")

        slides = generate_content(topic, slide_count)

        create_presentation(topic, slides)

    except Exception as e:
        print("Error:", e)