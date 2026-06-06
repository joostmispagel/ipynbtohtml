import nbformat
from nbconvert import HTMLExporter
import os


def konvertiere_notebook_zu_html(notebook_pfad):
    if not os.path.exists(notebook_pfad):
        print(f"Fehler: Die Datei '{notebook_pfad}' wurde nicht gefunden.")
        return

    basis_name = os.path.splitext(notebook_pfad)[0]
    html_pfad = f"{basis_name}.html"

    print(f"Lese Notebook '{notebook_pfad}' ein...")

    try:
        with open(notebook_pfad, 'r', encoding='utf-8') as f:
            notebook = nbformat.read(f, as_version=4)

        html_exporter = HTMLExporter()

        print("Konvertiere zu HTML...")
        html_daten, ressourcen = html_exporter.from_notebook_node(notebook)

        with open(html_pfad, 'w', encoding='utf-8') as f:
            f.write(html_daten)

        print(f"\nErfolgreich! Die HTML-Datei wurde gespeichert unter:\n--> {html_pfad}")

    except Exception as e:
        print(f"Bei der Konvertierung ist ein Fehler aufgetreten:\n{e}")


if __name__ == "__main__":

    mein_notebook = "name.ipynb"

    konvertiere_notebook_zu_html(mein_notebook)