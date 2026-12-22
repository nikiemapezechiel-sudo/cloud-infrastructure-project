# Cloud Infrastructure Project

## 1. Présentation du projet

Ce projet consiste à concevoir et déployer une infrastructure applicative conteneurisée à l'aide de Docker et Docker Compose.

L'architecture repose sur trois services principaux :

- **Nginx** : serveur Web et reverse proxy.
- **Python Flask** : application Web et logique applicative.
- **PostgreSQL** : système de gestion de base de données relationnelle.

L'objectif est de mettre en pratique les concepts de conteneurisation, d'orchestration, de communication interconteneurs, de persistance des données et de déploiement d'une infrastructure applicative.

## 2. Architecture technique

```text
             Utilisateur
                  |
                  v
           Nginx (8080)
          Reverse Proxy
                  |
                  v
          Flask (5000)
           Application
                  |
                  v
         PostgreSQL (5432)
             Database
```

Les services communiquent à travers le réseau Docker créé automatiquement par Docker Compose.

## 3. Technologies utilisées

| Technologie | Rôle |
|---|---|
| Docker | Conteneurisation |
| Docker Compose | Orchestration des services |
| Nginx | Reverse proxy |
| Python | Langage de programmation |
| Flask | Framework Web |
| PostgreSQL | Base de données |
| Git | Gestion de versions |
| GitHub | Hébergement du code source |

## 4. Structure du projet

```text
cloud-infrastructure-project/
│
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── nginx/
│   └── nginx.conf
│
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

## 5. Prérequis

Avant de démarrer le projet, il faut disposer de :

- Docker Desktop
- Docker Compose
- Git

## 6. Installation et déploiement

### Cloner le dépôt

```bash
git clone https://github.com/nikiemapezechiel-sudo/cloud-infrastructure-project.git
cd cloud-infrastructure-project
```

### Configurer les variables d'environnement

Copier le modèle de configuration :

```bash
cp .env.example .env
```

Sous PowerShell :

```powershell
Copy-Item .env.example .env
```

Modifier ensuite le fichier `.env` avec des identifiants personnels et sécurisés.

### Démarrer l'infrastructure

```bash
docker compose up -d --build
```

### Vérifier les conteneurs

```bash
docker compose ps
```

## 7. Tests de fonctionnement

L'application expose les routes suivantes :

| Route | Fonction |
|---|---|
| `/` | Page d'accueil |
| `/health` | Vérification de l'état de l'application |
| `/db-test` | Vérification de la connexion PostgreSQL |

Accès depuis le navigateur :

- http://localhost:8080/
- http://localhost:8080/health
- http://localhost:8080/db-test

## 8. Persistance des données

PostgreSQL utilise un volume Docker nommé `postgres_data`.

Ce volume permet de conserver les données de la base même après le redémarrage du conteneur.

## 9. Commandes utiles

```bash
# Démarrer les services
docker compose up -d

# Arrêter les services
docker compose down

# Afficher les conteneurs
docker compose ps

# Consulter les journaux
docker compose logs

# Reconstruire les images
docker compose up -d --build
```

**Attention :** ne pas utiliser `docker compose down -v` sans comprendre ses conséquences, car cette commande supprime également les volumes associés.

## 10. Auteur

Projet réalisé dans le cadre de la mise en pratique des technologies Cloud Computing, Docker et DevOps.

GitHub : [nikiemapezechiel-sudo](https://github.com/nikiemapezechiel-sudo)