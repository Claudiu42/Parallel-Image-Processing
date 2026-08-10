from pptx import Presentation

def inspect(filename):
    prs = Presentation(filename)
    print(f"Inspecting {filename}")
    for i, slide in enumerate(prs.slides):
        print(f"Slide {i}:")
        for j, shape in enumerate(slide.shapes):
            shape_type = type(shape).__name__
            text = ""
            if shape.has_text_frame:
                text = shape.text.replace('\n', ' ')[:100]
            print(f"  Shape {j} [{shape_type}]: ID={shape.shape_id}, Name='{shape.name}', Text='{text}'")

inspect('/home/claudiu/Licenta/documentatie/Poster-Absolventi-V3.pptx')
