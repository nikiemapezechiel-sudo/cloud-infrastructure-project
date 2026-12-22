# Cloud Infrastructure Project

## 1. Présentation du projet

Ce projet consiste à concevoir et déployer une infrastructure applicative conteneurisée à l'aide de Docker et Docker Compose.

L'architecture repose sur trois services principaux :

- **Nginx** : serveur Web et reverse proxy.
- **Python Flask** : application Web et logique applicative.
- **PostgreSQL** : système de gestion de base de données relationnelle.

L'objectif est de mettre en pratique les concepts de conteneurisation, d'orchestration, de communication interconteneurs, de persistance des données, de surveillance de l'état des services et de déploiement d'une infrastructure applicative.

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

Nginx reçoit les requêtes HTTP et les transmet à l'application Flask. Flask communique ensuite avec PostgreSQL pour accéder aux données.

## Sécurité et durcissement des conteneurs

Une attention particulière a été portée à la sécurisation de l'infrastructure Docker, notamment du conteneur hébergeant l'application Flask.

### Mesures de sécurité appliquées

- **Exécution sans privilèges root :** utilisation d'un utilisateur non privilégié (`appuser`) pour exécuter l'application.
- **Suppression des capacités Linux :** utilisation de `cap_drop: ALL` afin de supprimer les capacités Linux du conteneur.
- **Prévention de l'acquisition de nouveaux privilèges :** activation de `no-new-privileges:true`.
- **Système de fichiers en lecture seule :** activation de `read_only: true` pour empêcher les modifications du système de fichiers principal.
- **Répertoire temporaire isolé :** utilisation de `tmpfs` pour fournir un espace temporaire accessible en écriture dans `/tmp`.
- **Limitation des processus :** configuration de `pids_limit: 100`.
- **Limitation de la mémoire :** configuration de `mem_limit: 512m`.
- **Limitation du processeur :** configuration de `cpus: 1.0`.

### Protection de l'accès réseau

- L'application Flask est accessible uniquement à travers le reverse proxy Nginx sur le réseau Docker.
- Le port PostgreSQL (5432) n'est pas publié sur l'hôte.
- Seul le port HTTP 8080 de Nginx est exposé sur l'hôte.

### Surveillance et contrôle de santé

Un mécanisme `healthcheck` Docker permet de vérifier périodiquement l'état de l'application.

L'endpoint `/health` contrôle :
- le fonctionnement de l'application Flask ;
- la disponibilité de la base de données PostgreSQL.

### Vérifications réalisées

Les protections ont été vérifiées à l'aide de commandes Docker (`docker inspect`, `docker exec`) et de tests fonctionnels.

Les endpoints `/health` et `/db-test` ont également été testés avec succès après l'application des mesures de sécurisation.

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

**Important :** le fichier `.env` contient des informations sensibles et ne doit pas être publié sur GitHub.

### Démarrer l'infrastructure

```bash
docker compose up -d --build
```

### Vérifier les conteneurs

```bash
docker compose ps
```

## 7. Tests de fonctionnement et surveillance

L'application expose les routes suivantes :

| Route | Fonction |
|---|---|
| `/` | Page d'accueil |
| `/health` | Vérification de l'état de l'application et de la base de données |
| `/db-test` | Vérification de la connexion PostgreSQL |

Accès depuis le navigateur :

- http://localhost:8080/
- http://localhost:8080/health
- http://localhost:8080/db-test

### Vérification de l'état de santé

Le endpoint `/health` vérifie :

- Le fonctionnement de l'application Flask.
- La disponibilité de la base de données PostgreSQL.
- La capacité de l'application à exécuter une requête SQL.

Lorsque les deux services fonctionnent correctement, la réponse est :

```json
{
  "application": "healthy",
  "database": "healthy",
  "status": "healthy"
}
```

Si la base de données est indisponible, l'application retourne un état `unhealthy` avec le code HTTP 503.

### Healthcheck Docker

Un mécanisme de surveillance automatique (`healthcheck`) est configuré pour le conteneur Flask.

Il permet à Docker de vérifier périodiquement si l'application est opérationnelle en interrogeant le endpoint `/health`.

Paramètres de surveillance :

- Intervalle : 30 secondes.
- Délai d'attente : 10 secondes.
- Nombre de tentatives : 3.
- Période initiale : 10 secondes.

La commande suivante permet de consulter l'état des conteneurs :

```bash
docker compose ps
```

Le statut `healthy` indique que le contrôle de santé du conteneur a réussi.

## 8. Persistance des données

PostgreSQL utilise un volume Docker nommé `postgres_data`.

Ce volume permet de conserver les données de la base même après le redémarrage du conteneur.

La persistance a été vérifiée en redémarrant le conteneur PostgreSQL et en contrôlant que les données enregistrées étaient toujours disponibles.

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

# Consulter les journaux de l'application
docker compose logs app

# Reconstruire les images
docker compose up -d --build
```

**Attention :** ne pas utiliser `docker compose down -v` sans comprendre ses conséquences, car cette commande supprime également les volumes associés.

## 10. Auteur

Projet réalisé dans le cadre de la mise en pratique des technologies Cloud Computing, Docker et DevOps.

GitHub : [nikiemapezechiel-sudo](https://github.com/nikiemapezechiel-sudo)