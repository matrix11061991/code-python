# snippets/web_scraping/simple_scraper.py
"""
Collection de fonctions utilitaires pour le web scraping.

Auteur : matrix11061991
Licence : MIT

Dépendances :
    pip install requests beautifulsoup4
"""

import time
import csv
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


# ─────────────────────── Configuration ───────────────────────
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


# ─────────────────────── Fonctions ───────────────────────────
def fetch_html(url: str, timeout: int = 10) -> str:
    """Récupère le HTML brut d'une page web."""
    response = requests.get(url, headers=HEADERS, timeout=timeout)
    response.raise_for_status()
    return response.text


def get_soup(url: str) -> BeautifulSoup:
    """Retourne un objet BeautifulSoup à partir d'une URL."""
    return BeautifulSoup(fetch_html(url), "html.parser")


def extract_title(soup: BeautifulSoup) -> str:
    """Extrait le titre d'une page."""
    title = soup.find("title")
    return title.get_text(strip=True) if title else ""


def extract_links(soup: BeautifulSoup, base_url: str = "") -> list[str]:
    """Extrait tous les liens d'une page (URLs absolues)."""
    links = []
    for a in soup.find_all("a", href=True):
        links.append(urljoin(base_url, a["href"]))
    return links


def extract_images(soup: BeautifulSoup, base_url: str = "") -> list[str]:
    """Extrait toutes les URLs d'images d'une page."""
    images = []
    for img in soup.find_all("img", src=True):
        images.append(urljoin(base_url, img["src"]))
    return images


def extract_text(soup: BeautifulSoup, tag: str = "p") -> list[str]:
    """Extrait le texte de toutes les balises d'un type donné."""
    return [el.get_text(strip=True) for el in soup.find_all(tag) if el.get_text(strip=True)]


def extract_tables(soup: BeautifulSoup) -> list[list[list[str]]]:
    """Extrait toutes les tables HTML sous forme de listes imbriquées."""
    tables_data = []
    for table in soup.find_all("table"):
        rows = []
        for tr in table.find_all("tr"):
            cells = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
            if cells:
                rows.append(cells)
        tables_data.append(rows)
    return tables_data


def polite_delay(seconds: float = 1.0) -> None:
    """Pause entre deux requêtes pour respecter les serveurs."""
    time.sleep(seconds)


def is_valid_url(url: str) -> bool:
    """Vérifie qu'une URL est bien formée."""
    parsed = urlparse(url)
    return bool(parsed.scheme and parsed.netloc)


def save_to_csv(filepath: str, rows: list[dict], fieldnames: list[str]) -> None:
    """Sauvegarde une liste de dictionnaires dans un fichier CSV."""
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


# ─────────────────────── Démo ────────────────────────────────
if __name__ == "__main__":
    # Exemple : scraper les citations depuis quotes.toscrape.com
    # (site public prévu pour l'entraînement au scraping)
    url = "https://quotes.toscrape.com/"
    soup = get_soup(url)

    print("Titre de la page :", extract_title(soup))

    quotes = []
    for block in soup.find_all("div", class_="quote"):
        text = block.find("span", class_="text").get_text(strip=True)
        author = block.find("small", class_="author").get_text(strip=True)
        quotes.append({"citation": text, "auteur": author})

    print(f"\n{len(quotes)} citations trouvées :\n")
    for q in quotes[:3]:  # affiche les 3 premières
        print(f"💬 {q['citation']} — {q['auteur']}")

    # Sauvegarde dans un CSV
    save_to_csv("citations.csv", quotes, fieldnames=["citation", "auteur"])
    print("\n✅ Résultats sauvegardés dans citations.csv")

    # Respect des serveurs
    polite_delay(1.0)
