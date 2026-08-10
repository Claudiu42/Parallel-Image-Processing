import sys
import zipfile
import xml.etree.ElementTree as ET

def read_pptx(path):
    print(f"--- Presentation: {path} ---")
    try:
        with zipfile.ZipFile(path) as z:
            slides = [f for f in z.namelist() if f.startswith('ppt/slides/slide') and f.endswith('.xml')]
            for slide_name in sorted(slides):
                xml_content = z.read(slide_name)
                root = ET.fromstring(xml_content)
                texts = []
                # Find all text elements <a:t>
                for elem in root.iter():
                    if elem.tag.endswith('}t'):
                        if elem.text:
                            texts.append(elem.text)
                
                print(f"{slide_name}: {' '.join(texts)}")
    except Exception as e:
        print(f"Error reading {path}: {e}")

if __name__ == "__main__":
    for p in sys.argv[1:]:
        read_pptx(p)
