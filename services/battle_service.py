import random

BASE_HP = 100
MAX_ROUNDS = 50


def simulate(c1, c2, seed=None):
    rng = random.Random(seed)

    hp = {c1.id: BASE_HP, c2.id: BASE_HP}
    damage_done = {c1.id: 0, c2.id: 0}
    evasions = {c1.id: 0, c2.id: 0}
    rounds = []

    # quien tenga mas agilidad ataca primero
    if c1.agility >= c2.agility:
        attacker, defender = c1, c2
    else:
        attacker, defender = c2, c1

    round_number = 0
    while hp[c1.id] > 0 and hp[c2.id] > 0 and round_number < MAX_ROUNDS:
        round_number += 1

        damage = attacker.strength / 10
        damage *= rng.uniform(0.8, 1.2)

        special = round_number % 3 == 0
        if special:
            damage += attacker.magic / 5

        bonus = round_number % 5 == 0
        if bonus:
            damage *= 1 + attacker.knowledge / 200

        evasion_chance = min(defender.agility / 200, 0.5)
        evaded = rng.random() < evasion_chance

        if evaded:
            damage = 0
            evasions[defender.id] += 1

        hp[defender.id] = max(0, hp[defender.id] - damage)
        damage_done[attacker.id] += damage

        rounds.append({
            "round": round_number,
            "attacker": attacker.name,
            "defender": defender.name,
            "damage": round(damage, 2),
            "evaded": evaded,
            "special_attack": special,
            "strategy_bonus": bonus,
            "defender_hp": round(hp[defender.id], 2),
        })

        if hp[defender.id] <= 0:
            break

        attacker, defender = defender, attacker

    if hp[c1.id] > hp[c2.id]:
        winner = c1
    elif hp[c2.id] > hp[c1.id]:
        winner = c2
    else:
        winner = c1 if c1.knowledge >= c2.knowledge else c2

    return {
        "winner": {"id": winner.id, "name": winner.name},
        "rounds_played": round_number,
        "rounds": rounds,
        "scores": [
            {
                "id": c1.id,
                "name": c1.name,
                "hp_remaining": round(hp[c1.id], 2),
                "damage_done": round(damage_done[c1.id], 2),
                "evasions": evasions[c1.id],
            },
            {
                "id": c2.id,
                "name": c2.name,
                "hp_remaining": round(hp[c2.id], 2),
                "damage_done": round(damage_done[c2.id], 2),
                "evasions": evasions[c2.id],
            },
        ],
    }
