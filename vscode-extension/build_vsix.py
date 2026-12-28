"""Packs this folder into lecture-note-styles.vsix. Run again after editing the CSS.

Then install it with:
code --install-extension lecture-note-styles.vsix --force
"""
import json
import zipfile
from pathlib import Path

HERE = Path(__file__).parent
p = json.loads((HERE / "package.json").read_text())

CONTENT_TYPES = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension=".json" ContentType="application/json"/>
<Default Extension=".css" ContentType="text/css"/>
<Default Extension=".vsixmanifest" ContentType="text/xml"/>
</Types>"""

MANIFEST = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
<Metadata>
<Identity Language="en-US" Id="{p['name']}" Version="{p['version']}" Publisher="{p['publisher']}"/>
<DisplayName>{p['displayName']}</DisplayName>
<Description xml:space="preserve">{p['description']}</Description>
<Categories>Other</Categories>
<Properties>
<Property Id="Microsoft.VisualStudio.Code.Engine" Value="{p['engines']['vscode']}"/>
<Property Id="Microsoft.VisualStudio.Code.ExtensionDependencies" Value="{','.join(p['extensionDependencies'])}"/>
</Properties>
</Metadata>
<Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
<Dependencies/>
<Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets>
</PackageManifest>"""

with zipfile.ZipFile(HERE / "lecture-note-styles.vsix", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", CONTENT_TYPES)
    z.writestr("extension.vsixmanifest", MANIFEST)
    for name in ("package.json", "lecture-notes.css"):
        z.write(HERE / name, f"extension/{name}")
