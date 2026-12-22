
# Image de base contenant Python
FROM python:3.12-slim

# Définir le répertoire de travail
WORKDIR /app

# Copier le fichier des dépendances
COPY requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY app.py .

# Indiquer le port utilisé par Flask
EXPOSE 5000

# Démarrer l'application
CMD ["python", "app.py"]
