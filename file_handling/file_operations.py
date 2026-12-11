# snippets/file_handling/file_operations.py
"""
Collection de fonctions utilitaires pour la manipulation de fichiers.

Auteur : matrix11061991
Licence : MIT
"""

from pathlib import Path
import shutil
import json
import csv


def read_file(filepath: str, encoding: str = "utf-8") -> str:
    """Lit le contenu d'un fichier texte et le retourne sous forme de chaîne."""
    return Path(filepath).read_text(encoding=encoding)


def write_file(filepath: str, content: str, encoding: str = "utf-8") -> None:
    """Écrit du contenu dans un fichier texte (crée le fichier s'il n'existe pas)."""
    Path(filepath).write_text(content, encoding=encoding)


def append_to_file(filepath: str, content: str, encoding: str = "utf-8") -> None:
    """Ajoute du contenu à la fin d'un fichier existant."""
    with open(filepath, "a", encoding=encoding) as f:
        f.write(content)


def read_lines(filepath: str, encoding: str = "utf-8") -> list[str]:
    """Retourne la liste des lignes d'un fichier (sans les sauts de ligne)."""
    return Path(filepath).read_text(encoding=encoding).splitlines()


def count_lines(filepath: str) -> int:
    """Compte le nombre de lignes d'un fichier."""
    return len(read_lines(filepath))


def list_files(folder: str, extension: str = None) -> list[Path]:
    """Liste les fichiers d'un dossier, avec filtre optionnel par extension."""
    path = Path(folder)
    files = [f for f in path.iterdir() if f.is_file()]
    if extension:
        files = [f for f in files if f.suffix == extension]
    return files


def copy_file(src: str, dst: str) -> None:
    """Copie un fichier d'un emplacement à un autre."""
    shutil.copy2(src, dst)


def move_file(src: str, dst: str) -> None:
    """Déplace un fichier d'un emplacement à un autre."""
    shutil.move(src, dst)


def delete_file(filepath: str) -> bool:
    """Supprime un fichier. Retourne True si la suppression a réussi."""
    path = Path(filepath)
    if path.exists() and path.is_file():
        path.unlink()
        return True
    return False


def get_file_size(filepath: str) -> int:
    """Retourne la taille d'un fichier en octets."""
    return Path(filepath).stat().st_size


def read_json(filepath: str, encoding: str = "utf-8") -> dict:
    """Charge et retourne le contenu d'un fichier JSON."""
    with open(filepath, "r", encoding=encoding) as f:
        return json.load(f)


def write_json(filepath: str, data: dict, indent: int = 2) -> None:
    """Écrit un dictionnaire dans un fichier JSON formaté."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_csv(filepath: str, delimiter: str = ",") -> list[dict]:
    """Lit un fichier CSV et retourne une liste de dictionnaires."""
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def write_csv(filepath: str, rows: list[dict], fieldnames: list[str]) -> None:
    """Écrit une liste de dictionnaires dans un fichier CSV."""
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


# ──────────────────────────── Démo ────────────────────────────
if __name__ == "__main__":
    # Exemple d'utilisation rapide
    write_file("demo.txt", "Bonjour\nCeci est un test.\n")
    print("Contenu :", read_file("demo.txt"))
    print("Lignes   :", count_lines("demo.txt"))

    write_json("demo.json", {"name": "matrix11061991", "lang": "Python"})
    print("JSON     :", read_json("demo.json"))

    # Nettoyage
    delete_file("demo.txt")
    delete_file("demo.json")
