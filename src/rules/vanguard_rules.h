#ifndef VANGUARD_RULES_H
#define VANGUARD_RULES_H

#include <stdbool.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define VG_MAX_PLAYERS 10
#define VG_TEAM_SIZE 5
#define VG_DEFAULT_HEALTH 100
#define VG_DEFAULT_ARMOR 100
#define VG_DEFAULT_MONEY 800
#define VG_MAX_MONEY 16000
#define VG_WALK_SPEED 250.0f
#define VG_SPRINT_SPEED 320.0f

typedef enum {
    VG_TEAM_NONE = 0,
    VG_TEAM_VANGUARD = 1,
    VG_TEAM_HOSTILE = 2
} vg_team_t;

typedef enum {
    VG_PHASE_LOBBY = 0,
    VG_PHASE_FREEZE = 1,
    VG_PHASE_LIVE = 2,
    VG_PHASE_ENDED = 3
} vg_phase_t;

typedef enum {
    VG_WEAPON_NONE = 0,
    VG_WEAPON_SIDEARM = 1,
    VG_WEAPON_RIFLE = 2,
    VG_WEAPON_SMG = 3,
    VG_WEAPON_SHOTGUN = 4
} vg_weapon_id_t;

typedef struct {
    bool connected;
    bool alive;
    bool reloading;
    uint8_t slot;
    vg_team_t team;
    vg_weapon_id_t weapon;
    int health;
    int armor;
    int money;
    int magazine;
    int reserve_ammo;
    int frags;
    int deaths;
    uint32_t next_fire_ms;
    uint32_t reload_finish_ms;
} vg_player_t;

typedef struct {
    vg_phase_t phase;
    vg_player_t players[VG_MAX_PLAYERS];
    int score_vanguard;
    int score_hostile;
    int round_number;
    int round_limit;
    int round_time_seconds;
    vg_team_t last_winner;
} vg_game_t;

void vg_game_init(vg_game_t *game, int round_limit, int round_time_seconds);
bool vg_player_connect(vg_game_t *game, int slot);
void vg_player_disconnect(vg_game_t *game, int slot);
bool vg_player_join_team(vg_game_t *game, int slot, vg_team_t team);
bool vg_game_start_round(vg_game_t *game);
bool vg_game_begin_live(vg_game_t *game);
vg_team_t vg_game_finish_round(vg_game_t *game, vg_team_t winner);
vg_team_t vg_game_check_elimination(vg_game_t *game);
bool vg_player_buy_weapon(vg_game_t *game, int slot, vg_weapon_id_t weapon);
int vg_player_fire(vg_game_t *game, int slot, uint32_t now_ms);
bool vg_player_start_reload(vg_game_t *game, int slot, uint32_t now_ms);
void vg_player_update(vg_game_t *game, int slot, uint32_t now_ms);
int vg_player_apply_damage(vg_game_t *game, int victim_slot, int damage);
bool vg_player_respawn(vg_game_t *game, int slot);
float vg_player_move_speed(const vg_player_t *player, bool sprinting);
int vg_game_team_count(const vg_game_t *game, vg_team_t team);

#ifdef __cplusplus
}
#endif

#endif
