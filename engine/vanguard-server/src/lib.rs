#![no_std]

extern crate alloc;
extern crate log;

use core::ffi::{CStr, c_int};

use xash3d_server::{
    entity::{
        delegate_entity, BaseEntity, Entity, EntityHandle, EntityPlayer, LastSound,
    },
    export::{ServerDll, export_dll, export_entity, impl_unsync_global},
    game_rules::GameRules,
    global_state::GlobalStateRef,
    private::impl_private,
    prelude::*,
    time::MapTime,
};

struct VanguardRules {
    engine: ServerEngineRef,
}

impl VanguardRules {
    fn install(engine: ServerEngineRef, global_state: GlobalStateRef) {
        global_state.set_game_rules(Self { engine });
    }
}

impl GameRules for VanguardRules {
    fn engine(&self) -> ServerEngineRef {
        self.engine
    }

    fn is_multiplayer(&self) -> bool {
        true
    }

    fn is_deathmatch(&self) -> bool {
        true
    }

    fn is_teamplay(&self) -> bool {
        true
    }

    fn get_game_description(&self) -> &'static CStr {
        c"VANGUARD"
    }

    fn can_have_item(&self, _player: &dyn EntityPlayer, _item: &dyn Entity) -> bool {
        false
    }

    fn player_got_item(&self, _player: &dyn EntityPlayer, _item: &dyn Entity) {}

    fn item_respawn(&self, _item: &dyn Entity) -> Option<(MapTime, xash3d_server::ffi::common::vec3_t)> {
        None
    }
}

struct VanguardWorld {
    base: BaseEntity,
}

impl Entity for VanguardWorld {
    delegate_entity!(base not { precache, spawn });

    fn precache(&mut self) {
        let engine = self.engine();
        engine.set_cvar(c"sv_gravity", c"800");
        engine.set_cvar(c"sv_stepsize", c"18");
        engine.set_cvar(c"room_type", c"0");
        VanguardRules::install(engine, self.global_state());
    }

    fn spawn(&mut self) {}
}

impl_private!(VanguardWorld {});

struct VanguardPlayer {
    base: BaseEntity,
}

impl CreateEntity for VanguardPlayer {
    fn create(base: BaseEntity) -> Self {
        Self { base }
    }
}

impl Entity for VanguardPlayer {
    delegate_entity!(base not { is_player });

    fn is_player(&self) -> bool {
        true
    }
}

impl EntityPlayer for VanguardPlayer {
    fn select_spawn_point(&self) -> EntityHandle {
        let engine = self.engine();
        if let Some(spot) = engine.entities().by_class_name(c"info_player_start".into()).first() {
            self.global_state().set_last_spawn(Some(spot));
            spot
        } else {
            log::error!("VANGUARD map has no info_player_start entity");
            engine.get_world_spawn_entity()
        }
    }

    fn pre_think(&self) {}

    fn post_think(&self) {}

    fn set_geiger_range(&self, _range: f32) {}

    fn is_net_client(&self) -> bool {
        true
    }

    fn env_sound(&self) -> Option<LastSound> {
        None
    }

    fn set_env_sound(&self, _last: Option<LastSound>) {}

    fn give_named_item(&self, _name: xash3d_server::csz::CStrThin) -> bool {
        false
    }
}

impl_private!(VanguardPlayer { EntityPlayer });

struct PlayerStart {
    base: BaseEntity,
}

impl CreateEntity for PlayerStart {
    fn create(base: BaseEntity) -> Self {
        Self { base }
    }
}

impl Entity for PlayerStart {
    delegate_entity!(base);
}

export_entity!(info_player_start, PlayerStart {});

struct DeathmatchStart {
    base: BaseEntity,
}

impl CreateEntity for DeathmatchStart {
    fn create(base: BaseEntity) -> Self {
        Self { base }
    }
}

impl Entity for DeathmatchStart {
    delegate_entity!(base);
}

export_entity!(info_player_deathmatch, DeathmatchStart {});

struct Dll {
    engine: ServerEngineRef,
    global_state: GlobalStateRef,
}

impl_unsync_global!(Dll);

impl ServerDll for Dll {
    type World = VanguardWorld;
    type Player = VanguardPlayer;

    fn new(engine: ServerEngineRef, global_state: GlobalStateRef) -> Self {
        Self { engine, global_state }
    }

    fn create_world(base: BaseEntity) -> VanguardWorld {
        VanguardWorld { base }
    }

    fn engine(&self) -> ServerEngineRef {
        self.engine
    }

    fn global_state(&self) -> GlobalStateRef {
        self.global_state
    }

    fn get_game_description_static() -> &'static CStr {
        c"VANGUARD"
    }
}

export_dll!(Dll);

use xash3d_allocator::System;

#[global_allocator]
static ALLOCATOR: System = System::new();

#[cfg(panic = "abort")]
#[panic_handler]
fn panic(info: &core::panic::PanicInfo) -> ! {
    log::error!("{info}");
    unsafe { libc::abort() }
}

#[cfg(panic = "abort")]
#[unsafe(no_mangle)]
fn rust_eh_personality() {}
