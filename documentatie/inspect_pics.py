import xml.etree.ElementTree as ET
import os

namespaces = {
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
}

# Parse rels
rels_tree = ET.parse('/home/claudiu/Licenta/documentatie/temp_pptx/ppt/slides/_rels/slide1.xml.rels')
rels_root = rels_tree.getroot()
rels = {}
for rel in rels_root.findall('.//{http://schemas.openxmlformats.org/package/2006/relationships}Relationship'):
    rels[rel.attrib['Id']] = rel.attrib['Target']

# Parse slide1.xml
tree = ET.parse('/home/claudiu/Licenta/documentatie/temp_pptx/ppt/slides/slide1.xml')
root = tree.getroot()

print("--- PICTURES ---")
for pic in root.findall('.//p:pic', namespaces):
    nvPicPr = pic.find('./p:nvPicPr/p:cNvPr', namespaces)
    name = nvPicPr.attrib.get('name', 'Unknown')
    
    blip = pic.find('./p:blipFill/a:blip', namespaces)
    if blip is not None:
        embed_id = blip.attrib.get('{' + namespaces['r'] + '}embed')
        target = rels.get(embed_id, 'Unknown Target')
    else:
        target = 'No Blip'
        
    xfrm = pic.find('./p:spPr/a:xfrm', namespaces)
    off = xfrm.find('./a:off', namespaces)
    ext = xfrm.find('./a:ext', namespaces)
    
    x = int(off.attrib['x']) / 914400 # convert EMUs to inches
    y = int(off.attrib['y']) / 914400
    cx = int(ext.attrib['cx']) / 914400
    cy = int(ext.attrib['cy']) / 914400
    
    print(f"Name: {name}, Target: {target}, Pos: ({x:.2f}, {y:.2f}), Size: {cx:.2f} x {cy:.2f} inches")

