"""Copy Quarto output to the existing GitHub Pages root without deleting other pages."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parents[1]
output = root / "_site"
if not (output / "index.html").is_file():
    raise SystemExit("Run quarto render before syncing the website.")
for source in output.rglob("*"):
    if source.is_file():
        destination = root / source.relative_to(output)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
shutil.copy2(root / "assets/Emmanuel_Sampson_Academic_CV.pdf", root / "Emmanuel_Sampson_CV.pdf")
print("Synced rendered pages. Existing professional profile and redirect pages preserved.")
