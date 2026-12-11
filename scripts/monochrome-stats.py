"""Convert the upstream cards to the profile's two monochrome palettes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

source, target = map(Path, sys.argv[1:])
target.mkdir(parents=True, exist_ok=True)
for name, source_name, palette in [
    ('activity.svg', 'summary-dark.svg', {'#0d0b07': '#101010', '#ffab1a': '#eeeeee', '#fff2cc': '#ffffff'}),
    ('weekly.svg', 'weekly-dark.svg', {'#0d0b07': '#f0f0f0', '#ffab1a': '#171717', '#fff2cc': '#000000'}),
]:
    svg = (source / source_name).read_text()
    if '#0d0b07' not in svg or '#ffab1a' not in svg:
        raise ValueError(f'Unexpected upstream palette in {source_name}')
    for original, replacement in palette.items():
        svg = svg.replace(original, replacement)
    ET.fromstring(svg)
    if '#ffab1a' in svg or '<desc' not in svg:
        raise ValueError(f'Invalid monochrome card: {name}')
    (target / name).write_text(svg)
