# RPG API

API REST para gestionar personajes de un juego de rol y simular batallas entre ellos.

Hecha con **FastAPI**, **SQLAlchemy (async)** y **PostgreSQL**.

## Estructura

```
rpg-api/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── seeds.py
├── routers/
│   ├── characters.py
│   └── battle.py
├── services/
│   └── battle_service.py
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Cómo correrlo

```bash
docker compose up --build
```

La API queda en `http://localhost:8001`. La documentación interactiva está en
`http://localhost:8001/docs`.

Al iniciar se crean las tablas y se cargan 5 personajes de ejemplo.

## Endpoints

### Personajes

- `POST   /characters` — crear
- `GET    /characters` — listar
- `GET    /characters/{id}` — consultar
- `PUT    /characters/{id}` — actualizar
- `DELETE /characters/{id}` — eliminar

Cuerpo de un personaje:

```json
{
  "name": "Aragorn",
  "skin_color": "fair",
  "race": "Ranger",
  "strength": 85,
  "agility": 70,
  "magic": 30,
  "knowledge": 75
}
```

Las cuatro estadísticas van entre 1 y 100.

### Batalla

```
POST /battle
{ "character1_id": 1, "character2_id": 2 }
```

## Lógica de combate

- HP base = 100, máximo 50 rondas.
- El de mayor agilidad ataca primero.
- Daño base = `fuerza / 10` con variación aleatoria entre 0.8 y 1.2.
- Cada 3 rondas: ataque especial mágico = `magia / 5` extra.
- Cada 5 rondas: bonus estratégico = multiplica daño por `1 + conocimiento/200`.
- Evasión del defensor = `agilidad / 200` (máximo 50%).
- Gana el que deje al otro en 0 HP, o el de más HP si se llega al límite de rondas.

## Ejemplos con curl

```bash
# listar
curl http://localhost:8001/characters

# crear
curl -X POST http://localhost:8001/characters \
  -H "Content-Type: application/json" \
  -d '{"name":"Aragorn","skin_color":"fair","race":"Ranger","strength":85,"agility":70,"magic":30,"knowledge":75}'

# consultar
curl http://localhost:8001/characters/1

# actualizar
curl -X PUT http://localhost:8001/characters/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"Thorin","skin_color":"fair","race":"Warrior","strength":95,"agility":45,"magic":15,"knowledge":55}'

# eliminar
curl -X DELETE http://localhost:8001/characters/1

# batalla
curl -X POST http://localhost:8001/battle \
  -H "Content-Type: application/json" \
  -d '{"character1_id":1,"character2_id":2}'
```
