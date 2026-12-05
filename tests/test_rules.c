#include "vanguard_rules.h"

#include <assert.h>
#include <stdio.h>

static void connect_two_teams(vg_game_t *game)
{
    assert(vg_player_connect(game, 0));
    assert(vg_player_connect(game, 1));
    assert(vg_player_join_team(game, 0, VG_TEAM_VANGUARD));
    assert(vg_player_join_team(game, 1, VG_TEAM_HOSTILE));
}

int main(void)
{
    vg_game_t game;
    int applied;

    vg_game_init(&game, 13, 120);
    assert(game.phase == VG_PHASE_LOBBY);
    assert(game.round_limit == 13);
    assert(game.round_time_seconds == 120);

    connect_two_teams(&game);
    assert(vg_game_team_count(&game, VG_TEAM_VANGUARD) == 1);
    assert(vg_game_team_count(&game, VG_TEAM_HOSTILE) == 1);
    assert(vg_game_start_round(&game));
    assert(game.phase == VG_PHASE_FREEZE);
    assert(vg_game_begin_live(&game));
    assert(game.phase == VG_PHASE_LIVE);

    /* 35 incoming damage: 17 absorbed by armor, 18 reaches health. */
    applied = vg_player_apply_damage(&game, 1, 35);
    assert(applied == 18);
    assert(game.players[1].health == 82);
    assert(game.players[1].armor == 83);

    /* Remaining armor absorbs 83; health damage is capped at 82. */
    applied = vg_player_apply_damage(&game, 1, 200);
    assert(applied == 82);
    assert(game.players[1].health == 0);
    assert(game.players[1].armor == 0);
    assert(!game.players[1].alive);
    assert(game.players[1].deaths == 1);
    assert(vg_player_apply_damage(&game, 1, 10) == 0);

    /* Last player on Hostile is down: the round ends automatically. */
    assert(vg_game_check_elimination(&game) == VG_TEAM_VANGUARD);
    assert(game.score_vanguard == 1);
    assert(game.phase == VG_PHASE_ENDED);
    assert(vg_player_respawn(&game, 1));
    assert(game.players[1].health == VG_DEFAULT_HEALTH);
    assert(game.players[1].armor == VG_DEFAULT_ARMOR);
    assert(game.players[1].alive);

    /* Starting the next round restores every connected team member. */
    game.players[0].health = 25;
    game.players[0].armor = 10;
    assert(vg_game_start_round(&game));
    assert(game.round_number == 2);
    assert(game.players[0].health == VG_DEFAULT_HEALTH);
    assert(game.players[0].armor == VG_DEFAULT_ARMOR);
    assert(game.players[0].alive);
    assert(vg_game_begin_live(&game));
    assert(vg_game_check_elimination(&game) == VG_TEAM_NONE);

    assert(vg_player_move_speed(&game.players[0], false) == VG_WALK_SPEED);
    assert(vg_player_move_speed(&game.players[0], true) == VG_SPRINT_SPEED);
    assert(vg_player_move_speed(NULL, true) == 0.0f);

    vg_player_disconnect(&game, 0);
    assert(vg_game_team_count(&game, VG_TEAM_VANGUARD) == 0);
    assert(!vg_player_connect(&game, VG_MAX_PLAYERS));

    puts("VANGUARD rules core: all tests passed");
    return 0;
}
