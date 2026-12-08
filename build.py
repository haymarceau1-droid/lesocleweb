# Le site est en HTML pur : ce script ne génère rien, il copie juste les fichiers dans dist/.
# Il existe seulement pour que Cloudflare Pages fonctionne aussi avec la commande de build
# « python3 build.py » et le dossier de sortie « dist ». Sans commande de build, il est ignoré.
import shutil
from pathlib import Path
root = Path(__file__).parent
out = root / "dist"
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(root, out, ignore=shutil.ignore_patterns(".git", "dist", "build.py", "README.md"))
print("OK")
