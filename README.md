# 📚 Python Useful Codes

> Un dépôt regroupant une collection de snippets et codes Python utiles, prêts à être réutilisés dans vos projets.

---

## 📖 À propos

Ce repository a pour unique objectif de **centraliser et partager des codes Python utiles** que je rencontre ou développe au fil du temps. Chaque fichier est autonome, commenté et prêt à être copié/collé ou adapté selon vos besoins.

Pas de framework, pas de dépendances lourdes — juste du Python pur et utile.

---

## 📂 Contenu

Les codes sont organisés par thème dans le dossier `snippets/` :

| Dossier | Description |
|---------|-------------|
| `📁 file_handling/` | Lecture, écriture et manipulation de fichiers |
| `📁 web_scraping/` | Extraction de données depuis le web |
| `📁 data_processing/` | Traitement et transformation de données |
| `📁 utilities/` | Fonctions utilitaires diverses |
| `📁 automation/` | Scripts d'automatisation de tâches |
| `📁 api_requests/` | Appels et gestion d'API |

> ⚠️ La structure évolue régulièrement, n'hésitez pas à explorer.

---

## 🚀 Utilisation

### Prérequis

- Python **3.8+**

### Cloner le repository

```bash
git clone https://github.com/matrix11061991/python-useful-codes.git
cd python-useful-codes
```

### Installer les dépendances (optionnel)

Chaque snippet a ses propres dépendances. Si un `requirements.txt` est présent dans un dossier, installez-le :

```bash
pip install -r snippets/web_scraping/requirements.txt
```

### Exécuter un snippet

```bash
python snippets/utilities/rename_files.py
```

---

## 🧩 Exemple de snippet

```python
# snippets/utilities/rename_files.py
from pathlib import Path

def batch_rename(folder: str, prefix: str):
    """Renomme tous les fichiers d'un dossier avec un préfixe."""
    for i, file in enumerate(Path(folder).iterdir(), start=1):
        if file.is_file():
            new_name = file.with_name(f"{prefix}_{i}{file.suffix}")
            file.rename(new_name)
            print(f"✅ {file.name} -> {new_name.name}")

if __name__ == "__main__":
    batch_rename("./mon_dossier", "fichier")
```

---

## 🤝 Contribution

Les contributions sont **les bienvenues** ! Si vous avez un snippet utile à partager :

1. Forkez le projet
2. Créez une branche : `git checkout -b feature/mon-snippet`
3. Ajoutez votre code dans le dossier approprié (avec des commentaires clairs)
4. Commitez : `git commit -m "feat: ajout d'un snippet pour ..."`
5. Poussez : `git push origin feature/mon-snippet`
6. Ouvrez une Pull Request

### Règles simples

- ✅ Code lisible et commenté
- ✅ Respecter la [PEP 8](https://peps.python.org/pep-0008/)
- ✅ Un fichier = une fonctionnalité
- ❌ Pas de code malveillant ou non testé

---

## 📝 Licence

Ce projet est sous licence **MIT** — vous êtes libre de l'utiliser, le modifier et le partager.
Voir le fichier [LICENSE](LICENSE) pour plus de détails.

---

## ⭐ Soutien

Si ce repository vous est utile, n'hésitez pas à lui mettre une ⭐ !
Ça fait toujours plaisir et ça aide le projet à être visible.

---

## 📬 Contact

- **Auteur** : matrix11061991
- **GitHub** : [@matrix11061991](https://github.com/matrix11061991)

---

> 💡 *"Le meilleur code est celui qu'on peut réutiliser."*
