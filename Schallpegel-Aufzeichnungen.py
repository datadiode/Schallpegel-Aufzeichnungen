# Schallpegel-Aufzeichnungen.py
# SPDX-FileCopyrightText: none
# SPDX-License-Identifier: CC0-1.0
import os
import pandas
import zipfile
from datetime import datetime
from pathlib import Path

for p in Path('zip').glob('**/*.zip'):
    zipfile.ZipFile(Path(p.parent, p.name), 'r').extractall(Path('xls', p.parent, p.name))
    print(f"Unzipped: {p.parent}/{p.name}")

output_file = open("Schallpegel-Aufzeichnungen.js", "wb")
output_file.write(b"document.writeln(`<textarea id='content' cols='32' readonly>\n")

for p in Path('xls').glob('**/*.xls'):
    # Load Excel workbook
    excel_data = pandas.read_excel(Path(p.parent, p.name), sheet_name=None, skiprows=1)
    # Loop through each sheet and save as a separate CSV
    for sheet_name, data in excel_data.items():
        # Convert to ISO date
        data['Date'] = data['Date'].apply(lambda x: datetime.strptime(x, '%d.%m.%Y').strftime('%Y-%m-%d'))
        data.to_csv(output_file, index=False, header=False)
        print(f"Appended: {p.parent}/{p.name}")

output_file.write(b"</textarea>`);\n")
