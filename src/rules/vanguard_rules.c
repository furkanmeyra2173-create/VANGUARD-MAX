#include "vanguard_rules.h"

#include <stddef.h>
#include <string.h>

static bool valid_slot(int slot)
{
    return slot >= 0 && slot < VG_MAX_PLAYERS;
}

static int team_count_connected(const vg_game_t *game, vg_team_t team)
{
    int count = 0;
    int i;

    for (i = 0; i < VG_MAX_PLAYERS; ++i) {
        const vg_player_t *player = &game->players[i];
        if (player->connected && player->team == team) {
            ++count;
        }
    }
    return count;
}

static int team_count_alive(const vg_game_t *game, vg_team_t team)
{
    int count = 0;
    int i;

    for (i = 0; i < VG_MAX_PLAYERS; ++i) {
        const vg_player_t *player = &game->players[i];
        if (player->connected && player->alive && player->team == team) {
            ++count;
        }
    }
    return count;
}

void vg_game_init(vg_game_t *game, int round_limit, int round_time_seconds)
{
    int i;

    if (game == NULL) {
        return;
    }

    memset(game, 0, sizeof(*game));
    game->phase = VG_PHASE_LOBBY;
    game->round_limit = round_limit > 0 ? round_limit : 13;
    game->round_time_seconds = round_time_seconds > 0 ? round_time_seconds : 120;
    game->last_winner = VG_TEAM_NONE;

    for (i = 0; i < VG_MAX_PLAYERS; ++i) {
        game->players[i].slot = (uint8_t)i;
        game->players[i].health = VG_DEFAULT_HEALTH;
        game->players[i].armor = VG_DEFAULT_ARMOR;
    }
}

bool vg_player_connect(vg_game_t *game, int slot)
{
    vg_player_t *player;

    if (game == NULL || !valid_slot(slot)) {
        return false;
    }

    player = &game->players[slot];
    if (player->connected) {
        return false;
    }

    player->connected = true;
    player->alive = true;
    player->team = VG_TEAM_NONE;
    player->health = VG_DEFAULT_HEALTH;
    player->armor = VG_DEFAULT_ARMOR;
    player->frags = 0;
    player->deaths = 0;
    return true;
}

void vg_player_disconnect(vg_game_t *game, int slot)
{
    vg_player_t *player;

    if (game == NULL || !valid_slot(slot)) {
        return;
    }

    player = &game->players[slot];
    player->connected = false;
    player->alive = false;
    player->team = VG_TEAM_NONE;
}

bool vg_player_join_team(vg_game_t *game, int slot, vg_team_t team)
{
    vg_player_t *player;
    int current_count;

    if (game == NULL || !valid_slot(slot)) {
        return false;
    }
    if (team != VG_TEAM_VANGUARD && team != VG_TEAM_HOSTILE) {
        return false;
    }
    if (game->phase != VG_PHASE_LOBBY && game->phase != VG_PHASE_ENDED) {
        return false;
    }

    player = &game->players[slot];
    if (!player->connected) {
        return false;
    }

    current_count = team_count_connected(game, team);
    if (player->team != team && current_count >= VG_TEAM_SIZE) {
        return false;
    }

    player->team = team;
    player->alive = true;
    player->health = VG_DEFAULT_HEALTH;
    player->armor = VG_DEFAULT_ARMOR;
    return true;
}

int vg_game_team_count(const vg_game_t *game, vg_team_t team)
{
    if (game == NULL || (team != VG_TEAM_VANGUARD && team != VG_TEAM_HOSTILE)) {
        return 0;
    }
    return team_count_connected(game, team);
}

bool vg_game_start_round(vg_game_t *game)
{
    int i;

    if (game == NULL) {
        return false;
    }
    if (game->phase != VG_PHASE_LOBBY && game->phase != VG_PHASE_ENDED) {
        return false;
    }
    if (game->round_number >= game->round_limit) {
        return false;
    }
    if (team_count_connected(game, VG_TEAM_VANGUARD) == 0 ||
        team_count_connected(game, VG_TEAM_HOSTILE) == 0) {
        return false;
    }

    ++game->round_number;
    game->phase = VG_PHASE_FREEZE;
    game->last_winner = VG_TEAM_NONE;

    /* Every connected team member starts each round with full health and armor. */
    for (i = 0; i < VG_MAX_PLAYERS; ++i) {
        vg_player_t *player = &game->players[i];
        if (player->connected && player->team != VG_TEAM_NONE) {
            player->alive = true;
            player->health = VG_DEFAULT_HEALTH;
            player->armor = VG_DEFAULT_ARMOR;
        }
    }
    return true;
}

bool vg_game_begin_live(vg_game_t *game)
{
    if (game == NULL || game->phase != VG_PHASE_FREEZE) {
        return false;
    }
    game->phase = VG_PHASE_LIVE;
    return true;
}

vg_team_t vg_game_finish_round(vg_game_t *game, vg_team_t winner)
{
    if (game == NULL || game->phase != VG_PHASE_LIVE) {
        return VG_TEAM_NONE;
    }
    if (winner != VG_TEAM_VANGUARD && winner != VG_TEAM_HOSTILE) {
        return VG_TEAM_NONE;
    }

    if (winner == VG_TEAM_VANGUARD) {
        ++game->score_vanguard;
    } else {
        ++game->score_hostile;
    }
    game->last_winner = winner;
    game->phase = VG_PHASE_ENDED;
    return winner;
}

vg_team_t vg_game_check_elimination(vg_game_t *game)
{
    int vanguard_alive;
    int hostile_alive;

    if (game == NULL || game->phase != VG_PHASE_LIVE) {
        return VG_TEAM_NONE;
    }

    vanguard_alive = team_count_alive(game, VG_TEAM_VANGUARD);
    hostile_alive = team_count_alive(game, VG_TEAM_HOSTILE);

    if (vanguard_alive == 0 && hostile_alive > 0) {
        return vg_game_finish_round(game, VG_TEAM_HOSTILE);
    }
    if (hostile_alive == 0 && vanguard_alive > 0) {
        return vg_game_finish_round(game, VG_TEAM_VANGUARD);
    }
    return VG_TEAM_NONE;
}

int vg_player_apply_damage(vg_game_t *game, int victim_slot, int damage)
{
    vg_player_t *victim;
    int armor_absorbed;
    int health_damage;

    if (game == NULL || !valid_slot(victim_slot) || damage <= 0 ||
        game->phase != VG_PHASE_LIVE) {
        return 0;
    }

    victim = &game->players[victim_slot];
    if (!victim->connected || !victim->alive || victim->health <= 0) {
        return 0;
    }

    /* Armor absorbs up to half of incoming damage, at one armor per point. */
    armor_absorbed = damage / 2;
    if (armor_absorbed > victim->armor) {
        armor_absorbed = victim->armor;
    }
    victim->armor -= armor_absorbed;

    health_damage = damage - armor_absorbed;
    if (health_damage > victim->health) {
        health_damage = victim->health;
    }
    victim->health -= health_damage;

    if (victim->health == 0) {
        victim->alive = false;
        ++victim->deaths;
    }
    return health_damage;
}

bool vg_player_respawn(vg_game_t *game, int slot)
{
    vg_player_t *player;

    if (game == NULL || !valid_slot(slot) ||
        (game->phase != VG_PHASE_LOBBY && game->phase != VG_PHASE_ENDED)) {
        return false;
    }

    player = &game->players[slot];
    if (!player->connected || player->team == VG_TEAM_NONE) {
        return false;
    }

    player->health = VG_DEFAULT_HEALTH;
    player->armor = VG_DEFAULT_ARMOR;
    player->alive = true;
    return true;
}

float vg_player_move_speed(const vg_player_t *player, bool sprinting)
{
    if (player == NULL || !player->connected || !player->alive) {
        return 0.0f;
    }
    return sprinting ? VG_SPRINT_SPEED : VG_WALK_SPEED;
}
