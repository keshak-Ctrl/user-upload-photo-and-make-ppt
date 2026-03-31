from pptx import Presentation
import os

image_folder = "static/uploads"
images = os.listdir(image_folder)

prs = Presentation()

for img in images:
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    slide.shapes.add_picture(
        os.path.join(image_folder, img),
        0, 0,
        width=prs.slide_width
    )

prs.save("event_gallery.pptx")
print("PPT created successfully!")