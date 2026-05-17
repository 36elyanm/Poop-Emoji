# Poop Emoji Minecraft Add-on

A Minecraft Bedrock / Education Edition add-on that adds a **Poop Emoji** mob
that spawns naturally in the world.

## Compatibility

| Edition | Version |
|---------|---------|
| Bedrock Edition | 1.21.132 |
| Bedrock Edition | 26.1 |
| Education Edition | 1.21.132 |

Minimum engine version: **1.21.0**

## Features

- Poop Emoji mob spawns naturally on grass in plains, forest, taiga, jungle, and swamp biomes
- Idle bobbing + gentle rotation animation; wobbles side-to-side when walking
- Spawn egg (`poop_emoji:poop_spawn_egg`) — brown egg with gold overlay
- Summon via command: `/summon poop_emoji:poop`
- Interact (poke) the emoji; it will react and look at nearby players

## File Structure

```
poop_emoji_BP/          Behavior Pack
  manifest.json
  pack_icon.png
  entities/
    poop_emoji.json     Entity behavior definition
  spawn_rules/
    poop_emoji.json     Natural spawn rules
  items/
    poop_emoji_spawn_egg.json

poop_emoji_RP/          Resource Pack
  manifest.json
  pack_icon.png
  entity/
    poop_emoji.entity.json   Client-side entity definition
  models/entity/
    poop_emoji.geo.json      Blocky poop emoji geometry
  animations/
    poop_emoji.animations.json
  render_controllers/
    poop_emoji.render_controllers.json
  textures/
    entity/poop_emoji.png    64x64 UV texture (brown + eyes + smile)
    items/poop_emoji_spawn_egg.png
  texts/
    en_US.lang
    languages.json
```

## Installation

### Method A — Double-click (easiest)
1. Run `python3 build_mcaddon.py` to produce `poop_emoji.mcaddon`
2. Double-click `poop_emoji.mcaddon` — Minecraft will import both packs

### Method B — Manual
1. Copy `poop_emoji_BP/` into your `development_behavior_packs/` folder
2. Copy `poop_emoji_RP/` into your `development_resource_packs/` folder
3. Create or open a world → Settings → activate both packs

## Building

```bash
python3 build_mcaddon.py   # produces poop_emoji.mcaddon
```

## Commands

```
/summon poop_emoji:poop
/give @s poop_emoji:poop_spawn_egg
```