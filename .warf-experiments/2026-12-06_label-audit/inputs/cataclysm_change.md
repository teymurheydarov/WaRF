# Batch cataclysm_change: 44 changes

## base: 0dff26f:coordinates.cpp

commit 0dff26f845aac6a4423794c1502704ca3cababa3 (2024-06-28): Add typed standard coordinate constants + typify active_item_cache
file: src/coordinates.cpp

### The change
```
diff --git a/src/coordinates.cpp b/src/coordinates.cpp
index cb771f1f69..6378f9ef04 100644
--- a/src/coordinates.cpp
+++ b/src/coordinates.cpp
@@ -7,70 +7,86 @@ void real_coords::fromabs( const point &abs )
     const point norm( std::abs( abs.x ), std::abs( abs.y ) );
     abs_pos = abs;
 
     if( abs.x < 0 ) {
         abs_sub.x = ( abs.x - SEEX + 1 ) / SEEX;
         sub_pos.x = SEEX - 1 - ( ( norm.x - 1 ) % SEEX );
         abs_om.x = ( abs_sub.x - subs_in_om_n ) / subs_in_om;
         om_sub.x = subs_in_om_n - ( ( ( norm.x - 1 ) / SEEX ) % subs_in_om );
     } else {
         abs_sub.x = norm.x / SEEX;
         sub_pos.x = abs.x % SEEX;
         abs_om.x = abs_sub.x / subs_in_om;
         om_sub.x = abs_sub.x % subs_in_om;
     }
     om_pos.x = om_sub.x / 2;
 
     if( abs.y < 0 ) {
         abs_sub.y = ( abs.y - SEEY + 1 ) / SEEY;
         sub_pos.y = SEEY - 1 - ( ( norm.y - 1 ) % SEEY );
         abs_om.y = ( abs_sub.y - subs_in_om_n ) / subs_in_om;
         om_sub.y = subs_in_om_n - ( ( ( norm.y - 1 ) / SEEY ) % subs_in_om );
     } else {
         abs_sub.y = norm.y / SEEY;
         sub_pos.y = abs.y % SEEY;
         abs_om.y = abs_sub.y / subs_in_om;
         om_sub.y = abs_sub.y % subs_in_om;
     }
     om_pos.y = om_sub.y / 2;
 }
 
+point_rel_ms rebase_rel( point_sm_ms p )
+{
+    return point_rel_ms( p.raw() );
+}
 point_rel_ms rebase_rel( point_omt_ms p )
 {
     return point_rel_ms( p.raw() );
 }
 point_rel_ms rebase_rel( point_bub_ms p )
 {
     return point_rel_ms( p.raw() );
 }
+point_sm_ms rebase_sm( point_rel_ms p )
+{
+    return point_sm_ms( p.raw() );
+}
 point_omt_ms rebase_omt( point_rel_ms p )
 {
     return point_omt_ms( p.raw() );
 }
 point_bub_ms rebase_bub( point_rel_ms p )
 {
     return point_bub_ms( p.raw() );
 }
+tripoint_rel_ms rebase_rel( tripoint_sm_ms p )
+{
+    return tripoint_rel_ms( p.raw() );
+}
 tripoint_rel_ms rebase_rel( tripoint_omt_ms p )
 {
     return tripoint_rel_ms( p.raw() );
 }
 tripoint_rel_ms rebase_rel( tripoint_bub_ms p )
 {
     return tripoint_rel_ms( p.raw() );
 }
+tripoint_sm_ms rebase_sm( tripoint_rel_ms p )
+{
+    return tripoint_sm_ms( p.raw() );
+}
 tripoint_omt_ms rebase_omt( tripoint_rel_ms p )
 {
     return tripoint_omt_ms( p.raw() );
 }
 tripoint_bub_ms rebase_bub( tripoint_rel_ms p )
 {
     return tripoint_bub_ms( p.raw() );
 }
 point_bub_ms rebase_bub( point_omt_ms p )
 {
     return point_bub_ms( p.raw() );
 }
 tripoint_bub_ms rebase_bub( tripoint_omt_ms p )
 {
     return tripoint_bub_ms( p.raw() );
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

point_rel_ms rebase_rel( point_sm_ms p )
{
    return point_rel_ms( p.raw() );
}

    return point_rel_ms( p.raw() );
}
point_rel_ms rebase_rel( point_omt_ms p )
{
    return point_rel_ms( p.raw() );
}
point_rel_ms rebase_rel( point_bub_ms p )
{
    return point_rel_ms( p.raw() );
}
point_sm_ms rebase_sm( point_rel_ms p )
{
    return point_sm_ms( p.raw() );
}
point_omt_ms rebase_omt( point_rel_ms p )
{
    return point_omt_ms( p.raw() );
}
point_bub_ms rebase_bub( point_rel_ms p )
{
    return point_bub_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_sm_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_omt_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_bub_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_sm_ms rebase_sm( tripoint_rel_ms p )
{
    return tripoint_sm_ms( p.raw() );
}
tripoint_omt_ms rebase_omt( tripoint_rel_ms p )
{
    return tripoint_omt_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_rel_ms p )
{
    return tripoint_bub_ms( p.raw() );
}
point_bub_ms rebase_bub( point_omt_ms p )
{
    return point_bub_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_omt_ms p )
{
    return tripoint_bub_ms( p.raw() );
}

point_sm_ms rebase_sm( point_rel_ms p )
{
    return point_sm_ms( p.raw() );
}

    return point_sm_ms( p.raw() );
}
point_omt_ms rebase_omt( point_rel_ms p )
{
    return point_omt_ms( p.raw() );
}
point_bub_ms rebase_bub( point_rel_ms p )
{
    return point_bub_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_sm_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_omt_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_bub_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_sm_ms rebase_sm( tripoint_rel_ms p )
{
    return tripoint_sm_ms( p.raw() );
}
tripoint_omt_ms rebase_omt( tripoint_rel_ms p )
{
    return tripoint_omt_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_rel_ms p )
{
    return tripoint_bub_ms( p.raw() );
}
point_bub_ms rebase_bub( point_omt_ms p )
{
    return point_bub_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_omt_ms p )
{
    return tripoint_bub_ms( p.raw() );
}

tripoint_rel_ms rebase_rel( tripoint_sm_ms p )
{
    return tripoint_rel_ms( p.raw() );
}

    return tripoint_rel_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_omt_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_rel_ms rebase_rel( tripoint_bub_ms p )
{
    return tripoint_rel_ms( p.raw() );
}
tripoint_sm_ms rebase_sm( tripoint_rel_ms p )
{
    return tripoint_sm_ms( p.raw() );
}
tripoint_omt_ms rebase_omt( tripoint_rel_ms p )
{
    return tripoint_omt_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_rel_ms p )
{
    return tripoint_bub_ms( p.raw() );
}
point_bub_ms rebase_bub( point_omt_ms p )
{
    return point_bub_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_omt_ms p )
{
    return tripoint_bub_ms( p.raw() );
}

tripoint_sm_ms rebase_sm( tripoint_rel_ms p )
{
    return tripoint_sm_ms( p.raw() );
}

    return tripoint_sm_ms( p.raw() );
}
tripoint_omt_ms rebase_omt( tripoint_rel_ms p )
{
    return tripoint_omt_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_rel_ms p )
{
    return tripoint_bub_ms( p.raw() );
}
point_bub_ms rebase_bub( point_omt_ms p )
{
    return point_bub_ms( p.raw() );
}
tripoint_bub_ms rebase_bub( tripoint_omt_ms p )
{
    return tripoint_bub_ms( p.raw() );
}

```


## base: f2ccb12:mongroup.cpp

commit f2ccb1212842fda23daf5683cdd0ba59e0f7a5a8 (2021-03-25): Blacklist/Whitelist monsters by species (#48203)
file: src/mongroup.cpp

### The change
```
diff --git a/src/mongroup.cpp b/src/mongroup.cpp
index 02c84c8679..599a33a465 100644
--- a/src/mongroup.cpp
+++ b/src/mongroup.cpp
@@ -1,57 +1,60 @@
 #include "mongroup.h"
 
 #include <algorithm>
 #include <string>
 #include <utility>
 
 #include "assign.h"
 #include "calendar.h"
 #include "debug.h"
 #include "json.h"
 #include "mtype.h"
 #include "options.h"
 #include "rng.h"
 
 //  Frequency: If you don't use the whole 1000 points of frequency for each of
 //     the monsters, the remaining points will go to the defaultMonster.
 //     I.e. a group with 1 monster at frequency will have 50% chance to spawn
 //     the default monster.
 //     In the same spirit, if you have a total point count of over 1000, the
 //     default monster will never get picked, and nor will the others past the
 //     monster that makes the point count go over 1000
 
 std::map<mongroup_id, MonsterGroup> MonsterGroupManager::monsterGroupMap;
 MonsterGroupManager::t_string_set MonsterGroupManager::monster_blacklist;
 MonsterGroupManager::t_string_set MonsterGroupManager::monster_whitelist;
 MonsterGroupManager::t_string_set MonsterGroupManager::monster_categories_blacklist;
 MonsterGroupManager::t_string_set MonsterGroupManager::monster_categories_whitelist;
+MonsterGroupManager::t_string_set MonsterGroupManager::monster_species_blacklist;
+MonsterGroupManager::t_string_set MonsterGroupManager::monster_species_whitelist;
+
 static bool monster_whitelist_is_exclusive = false;
 
 /** @relates string_id */
 template<>
 bool string_id<MonsterGroup>::is_valid() const
 {
     return MonsterGroupManager::isValidMonsterGroup( *this );
 }
 
 /** @relates string_id */
 template<>
 const MonsterGroup &string_id<MonsterGroup>::obj() const
 {
     return MonsterGroupManager::GetMonsterGroup( *this );
 }
 
 bool mongroup::is_safe() const
 {
     return type.obj().is_safe;
 }
 
 bool mongroup::empty() const
 {
     return population <= 0 && monsters.empty();
 }
 
 void mongroup::clear()
 {
     population = 0;
     monsters.clear();
@@ -239,87 +242,100 @@ std::vector<mtype_id> MonsterGroupManager::GetMonstersFromGroup( const mongroup_
         monsters.push_back( elem.name );
     }
     return monsters;
 }
 
 bool MonsterGroupManager::isValidMonsterGroup( const mongroup_id &group )
 {
     return monsterGroupMap.count( group ) > 0;
 }
 
 const MonsterGroup &MonsterGroupManager::GetMonsterGroup( const mongroup_id &group )
 {
     const auto it = monsterGroupMap.find( group );
     if( it == monsterGroupMap.end() ) {
         debugmsg( "Unable to get the group '%s'", group.c_str() );
         // Initialize the group with a null-monster, it's ignored while spawning,
         // but it prevents further messages about invalid monster type id
         auto &g = monsterGroupMap[group];
         g.name = group;
         g.defaultMonster = mtype_id::NULL_ID();
         return g;
     } else {
         return it->second;
     }
 }
 
 void MonsterGroupManager::LoadMonsterBlacklist( const JsonObject &jo )
 {
     add_array_to_set( monster_blacklist, jo, "monsters" );
     add_array_to_set( monster_categories_blacklist, jo, "categories" );
+    add_array_to_set( monster_species_blacklist, jo, "species" );
 }
 
 void MonsterGroupManager::LoadMonsterWhitelist( const JsonObject &jo )
 {
     if( jo.has_string( "mode" ) && jo.get_string( "mode" ) == "EXCLUSIVE" ) {
         monster_whitelist_is_exclusive = true;
     }
     add_array_to_set( monster_whitelist, jo, "monsters" );
     add_array_to_set( monster_categories_whitelist, jo, "categories" );
+    add_array_to_set( monster_species_whitelist, jo, "species" );
+
 }
 
 bool MonsterGroupManager::monster_is_blacklisted( const mtype_id &m )
 {
     if( monster_whitelist.count( m.str() ) > 0 ) {
         return false;
     }
     const mtype &mt = m.obj();
     for( const auto &elem : monster_categories_whitelist ) {
         if( mt.categories.count( elem ) > 0 ) {
             return false;
         }
     }
+    for( const auto &elem : monster_species_whitelist ) {
+        if( mt.in_species( species_id( elem ) ) ) {
+            return false;
+        }
+    }
     for( const auto &elem : monster_categories_blacklist ) {
         if( mt.categories.count( elem ) > 0 ) {
             return true;
         }
     }
+    for( const auto &elem : monster_species_blacklist ) {
+        if( mt.in_species( species_id( elem ) ) ) {
+            return true;
+        }
+    }
     if( monster_blacklist.count( m.str() ) > 0 ) {
         return true;
     }
     // Return true if the whitelist mode is exclusive and either whitelist is populated.
     return monster_whitelist_is_exclusive &&
            ( !monster_whitelist.empty() || !monster_categories_whitelist.empty() );
 }
 
 void MonsterGroupManager::FinalizeMonsterGroups()
 {
     for( const std::string &mtid : monster_whitelist ) {
         if( !mtype_id( mtid ).is_valid() ) {
             debugmsg( "monster on whitelist %s does not exist", mtid.c_str() );
         }
     }
     for( const std::string &mtid : monster_blacklist ) {
         if( !mtype_id( mtid ).is_valid() ) {
             debugmsg( "monster on blacklist %s does not exist", mtid.c_str() );
         }
     }
     // Further, remove all blacklisted monsters
     for( auto &elem : monsterGroupMap ) {
         MonsterGroup &mg = elem.second;
         for( FreqDef::iterator c = mg.monsters.begin(); c != mg.monsters.end(); ) {
             if( MonsterGroupManager::monster_is_blacklisted( c->name ) ) {
                 c = mg.monsters.erase( c );
             } else {
                 ++c;
             }
         }

```


## base: fa2cd6b:overmap_noise.cpp

commit fa2cd6bba06800bf9a5dc361cc13d90be7b33d2d (2020-04-18): Correctly namespace more math functions.
file: src/overmap_noise.cpp

### The change
```
diff --git a/src/overmap_noise.cpp b/src/overmap_noise.cpp
index 10ff4d9405..fd4c7f9760 100644
--- a/src/overmap_noise.cpp
+++ b/src/overmap_noise.cpp
@@ -1,38 +1,38 @@
 #include <cmath>
 #include <algorithm>
 
 #include "overmap_noise.h"
 #include "simplexnoise.h"
 
 namespace om_noise
 {
 
 float om_noise_layer_forest::noise_at( const point &local_omt_pos ) const
 {
     const point p = global_omt_pos( local_omt_pos );
     float r = scaled_octave_noise_3d( 8, 0.5, 0.03, 0, 1, p.x, p.y, get_seed() );
-    r = powf( r, 2 );
+    r = std::pow( r, 2.0f );
 
     float d = scaled_octave_noise_3d( 12, 0.5, 0.07, 0, 1, p.x, p.y, get_seed() );
-    d = powf( d, 3 );
+    d = std::pow( d, 3.0f );
 
     return std::max( 0.0f, r - d * 0.5f );
 }
 
 float om_noise_layer_floodplain::noise_at( const point &local_omt_pos ) const
 {
     const point p = global_omt_pos( local_omt_pos );
     float r = scaled_octave_noise_3d( 8, 0.5, 0.05, 0, 1, p.x, p.y, get_seed() );
-    r = powf( r, 2 );
+    r = std::pow( r, 2.0f );
     return r;
 }
 
 float om_noise_layer_lake::noise_at( const point &local_omt_pos ) const
 {
     const point p = global_omt_pos( local_omt_pos );
     float r = scaled_octave_noise_3d( 16, 0.5, 0.002, 0, 1, p.x, p.y, get_seed() );
-    r = powf( r, 4 );
+    r = std::pow( r, 4.0f );
     return r;
 }
 
 } // namespace om_noise

```


## base: 70416a1:character.cpp

commit 70416a10db0e059d29b8cc596ea17574de7eecda (2021-01-15): Random blood type follows real world distribution
file: src/character.cpp

### The change
```
diff --git a/src/character.cpp b/src/character.cpp
index a4df57ec0f..f259721d7a 100644
--- a/src/character.cpp
+++ b/src/character.cpp
@@ -463,62 +463,88 @@ Character::Character() :
 
     *path_settings = pathfinding_settings{ 0, 1000, 1000, 0, true, true, true, false, true };
 
     move_mode = move_mode_id( "walk" );
     next_expected_position = cata::nullopt;
 }
 // *INDENT-ON*
 
 Character::~Character() = default;
 Character::Character( Character && ) = default;
 Character &Character::operator=( Character && ) = default;
 
 void Character::setID( character_id i, bool force )
 {
     if( id.is_valid() && !force ) {
         debugmsg( "tried to set id of a npc/player, but has already a id: %d", id.get_value() );
     } else if( !i.is_valid() && !force ) {
         debugmsg( "tried to set invalid id of a npc/player: %d", i.get_value() );
     } else {
         id = i;
     }
 }
 
 character_id Character::getID() const
 {
     return this->id;
 }
 
 void Character::randomize_blood()
 {
-    my_blood_type = static_cast<blood_type>( rng( 0, static_cast<int>( blood_type::num_bt ) - 1 ) );
-    blood_rh_factor = one_in( 2 );
+    // Blood type distribution data is taken from this study on blood types of
+    // COVID-19 patients presented to five major hospitals in Massachusetts:
+    // https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7354354/
+    // and is adjusted for racial/ethnic distribution in game, which is defined in
+    // data/json/npcs/appearance_trait_groups.json
+    static const std::array<std::tuple<double, blood_type, bool>, 8> blood_type_distribution = {{
+            std::make_tuple( 0.3821, blood_type::blood_O, true ),
+            std::make_tuple( 0.0387, blood_type::blood_O, false ),
+            std::make_tuple( 0.3380, blood_type::blood_A, true ),
+            std::make_tuple( 0.0414, blood_type::blood_A, false ),
+            std::make_tuple( 0.1361, blood_type::blood_B, true ),
+            std::make_tuple( 0.0134, blood_type::blood_B, false ),
+            std::make_tuple( 0.0437, blood_type::blood_AB, true ),
+            std::make_tuple( 0.0066, blood_type::blood_AB, false )
+        }
+    };
+    const double x = rng_float( 0.0, 1.0 );
+    double cumulative_prob = 0.0;
+    for( const std::tuple<double, blood_type, bool> &type : blood_type_distribution ) {
+        cumulative_prob += std::get<0>( type );
+        if( x <= cumulative_prob ) {
+            my_blood_type = std::get<1>( type );
+            blood_rh_factor = std::get<2>( type );
+            return;
+        }
+    }
+    my_blood_type = blood_type::blood_AB;
+    blood_rh_factor = false;
 }
 
 field_type_id Character::bloodType() const
 {
     if( has_trait( trait_ACIDBLOOD ) ) {
         return fd_acid;
     }
     if( has_trait( trait_THRESH_PLANT ) ) {
         return fd_blood_veggy;
     }
     if( has_trait( trait_THRESH_INSECT ) || has_trait( trait_THRESH_SPIDER ) ) {
         return fd_blood_insect;
     }
     if( has_trait( trait_THRESH_CEPHALOPOD ) ) {
         return fd_blood_invertebrate;
     }
     return fd_blood;
 }
 field_type_id Character::gibType() const
 {
     return fd_gibs_flesh;
 }
 
 bool Character::in_species( const species_id &spec ) const
 {
     return spec == species_HUMAN;
 }
 
 bool Character::is_warm() const
 {

```


## base: 1f8e1d9:npc_class.cpp

commit 1f8e1d9c25b427db2e28ae150993eba43bb2908e (2019-08-19): Remove translated_string_reader: npc_class
file: src/npc_class.cpp

### The change
```
diff --git a/src/npc_class.cpp b/src/npc_class.cpp
index be636e56ef..3c4be148a1 100644
--- a/src/npc_class.cpp
+++ b/src/npc_class.cpp
@@ -206,62 +206,62 @@ static distribution load_distribution( JsonObject &jo )
         }
 
         return ret;
     }
 
     jo.throw_error( "Invalid distribution" );
     return distribution();
 }
 
 static distribution load_distribution( JsonObject &jo, const std::string &name )
 {
     if( !jo.has_member( name ) ) {
         return distribution();
     }
 
     if( jo.has_float( name ) ) {
         return distribution::constant( jo.get_float( name ) );
     }
 
     if( jo.has_object( name ) ) {
         JsonObject obj = jo.get_object( name );
         return load_distribution( obj );
     }
 
     jo.throw_error( "Invalid distribution type", name );
     return distribution();
 }
 
 void npc_class::load( JsonObject &jo, const std::string & )
 {
-    mandatory( jo, was_loaded, "name", name, translated_string_reader );
-    mandatory( jo, was_loaded, "job_description", job_description, translated_string_reader );
+    mandatory( jo, was_loaded, "name", name );
+    mandatory( jo, was_loaded, "job_description", job_description );
 
     optional( jo, was_loaded, "common", common, true );
     bonus_str = load_distribution( jo, "bonus_str" );
     bonus_dex = load_distribution( jo, "bonus_dex" );
     bonus_int = load_distribution( jo, "bonus_int" );
     bonus_per = load_distribution( jo, "bonus_per" );
 
     optional( jo, was_loaded, "shopkeeper_item_group", shopkeeper_item_group, "EMPTY_GROUP" );
     optional( jo, was_loaded, "worn_override", worn_override );
     optional( jo, was_loaded, "carry_override", carry_override );
     optional( jo, was_loaded, "weapon_override", weapon_override );
 
     if( jo.has_array( "traits" ) ) {
         traits = trait_group::load_trait_group( *jo.get_raw( "traits" ), "collection" );
     }
 
     /* Mutation rounds can be specified as follows:
      *   "mutation_rounds": {
      *     "ANY" : { "constant": 1 },
      *     "INSECT" : { "rng": [1, 3] }
      *   }
      */
     if( jo.has_object( "mutation_rounds" ) ) {
         const std::map<std::string, mutation_category_trait> &mutation_categories =
             mutation_category_trait::get_all();
         auto jo2 = jo.get_object( "mutation_rounds" );
         for( auto &mutation : jo2.get_member_names() ) {
             const auto category_match = [&mutation]( const std::pair<const std::string, mutation_category_trait>
             &p ) {
                 return p.second.id == mutation;
@@ -312,68 +312,68 @@ const npc_class_id &npc_class::from_legacy_int( int i )
 {
     if( i < 0 || static_cast<size_t>( i ) >= legacy_ids.size() ) {
         debugmsg( "Invalid legacy class id: %d", i );
         return npc_class_id::NULL_ID();
     }
 
     return legacy_ids[ i ];
 }
 
 const std::vector<npc_class> &npc_class::get_all()
 {
     return npc_class_factory.get_all();
 }
 
 const npc_class_id &npc_class::random_common()
 {
     std::list<const npc_class_id *> common_classes;
     for( const auto &pr : npc_class_factory.get_all() ) {
         if( pr.common ) {
             common_classes.push_back( &pr.id );
         }
     }
 
     if( common_classes.empty() || one_in( common_classes.size() ) ) {
         return NC_NONE;
     }
 
     return *random_entry( common_classes );
 }
 
-const std::string &npc_class::get_name() const
+std::string npc_class::get_name() const
 {
-    return name;
+    return name.translated();
 }
 
-const std::string &npc_class::get_job_description() const
+std::string npc_class::get_job_description() const
 {
-    return job_description;
+    return job_description.translated();
 }
 
 const Group_tag &npc_class::get_shopkeeper_items() const
 {
     return shopkeeper_item_group;
 }
 
 int npc_class::roll_strength() const
 {
     return dice( 4, 3 ) + bonus_str.roll();
 }
 
 int npc_class::roll_dexterity() const
 {
     return dice( 4, 3 ) + bonus_dex.roll();
 }
 
 int npc_class::roll_intelligence() const
 {
     return dice( 4, 3 ) + bonus_int.roll();
 }
 
 int npc_class::roll_perception() const
 {
     return dice( 4, 3 ) + bonus_per.roll();
 }
 
 int npc_class::roll_skill( const skill_id &sid ) const
 {
     const auto &iter = skills.find( sid );


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return distribution();
}

void npc_class::load( JsonObject &jo, const std::string & )
{
    mandatory( jo, was_loaded, "name", name );
    mandatory( jo, was_loaded, "job_description", job_description );

    optional( jo, was_loaded, "common", common, true );
    bonus_str = load_distribution( jo, "bonus_str" );
    bonus_dex = load_distribution( jo, "bonus_dex" );
    bonus_int = load_distribution( jo, "bonus_int" );
    bonus_per = load_distribution( jo, "bonus_per" );

    optional( jo, was_loaded, "shopkeeper_item_group", shopkeeper_item_group, "EMPTY_GROUP" );
    optional( jo, was_loaded, "worn_override", worn_override );
    optional( jo, was_loaded, "carry_override", carry_override );
    optional( jo, was_loaded, "weapon_override", weapon_override );

    if( jo.has_array( "traits" ) ) {
        traits = trait_group::load_trait_group( *jo.get_raw( "traits" ), "collection" );
    }

                bionic_list[ bionic_id( bid )] = chance;
            }
        }
    }
}

const npc_class_id &npc_class::from_legacy_int( int i )
{
    if( i < 0 || static_cast<size_t>( i ) >= legacy_ids.size() ) {
        debugmsg( "Invalid legacy class id: %d", i );
        return npc_class_id::NULL_ID();
    }

    return legacy_ids[ i ];
}

const std::vector<npc_class> &npc_class::get_all()
{
    return npc_class_factory.get_all();
}

const npc_class_id &npc_class::random_common()
{
    std::list<const npc_class_id *> common_classes;
    for( const auto &pr : npc_class_factory.get_all() ) {
        if( pr.common ) {
            common_classes.push_back( &pr.id );
        }
    }

    if( common_classes.empty() || one_in( common_classes.size() ) ) {
        return NC_NONE;
    }

    return *random_entry( common_classes );
}

std::string npc_class::get_name() const
{
    return name.translated();
}

std::string npc_class::get_job_description() const
{
    return job_description.translated();
}

const Group_tag &npc_class::get_shopkeeper_items() const
{
    return shopkeeper_item_group;
}

int npc_class::roll_strength() const
{
    return dice( 4, 3 ) + bonus_str.roll();
}

int npc_class::roll_dexterity() const
{
    return dice( 4, 3 ) + bonus_dex.roll();
}

int npc_class::roll_intelligence() const
{
    return dice( 4, 3 ) + bonus_int.roll();
}

int npc_class::roll_perception() const
{
    return dice( 4, 3 ) + bonus_per.roll();
}

int npc_class::roll_skill( const skill_id &sid ) const
{
    const auto &iter = skills.find( sid );
    if( iter == skills.end() ) {
        return 0;
    }

    return std::max<int>( 0, iter->second.roll() );
}

distribution::distribution()
{
    generator_function = []() {
        return 0.0f;
    };
}

distribution::distribution( const distribution &d )
{
    generator_function = d.generator_function;
}

distribution::distribution( std::function<float()> gen )
{
    generator_function = gen;
}

float distribution::roll() const
{
    return generator_function();
}

distribution distribution::constant( float val )
{
    return distribution( [val]() {
        return val;
    } );
}

distribution distribution::one_in( float in )
{
    if( in <= 1.0f ) {
        debugmsg( "Invalid one_in: %.2f", in );
        return distribution();
    }

    return distribution( [in]() {
        return x_in_y( 1, in );
    } );
}

distribution distribution::rng_roll( int from, int to )
{
    return distribution( [from, to]() -> float {
        return rng( from, to );
    } );
}

distribution distribution::dice_roll( int sides, int size )
{
    if( sides < 1 || size < 1 ) {
        debugmsg( "Invalid dice: %d sides, %d sizes", sides, size );
        return distribution();
    }

    return distribution( [sides, size]() -> float {
        return dice( sides, size );
    } );
}

distribution distribution::operator+( const distribution &other ) const
{
    auto my_fun = generator_function;
    auto other_fun = other.generator_function;
    return distribution( [my_fun, other_fun]() {
        return my_fun() + other_fun();
    } );
}

distribution distribution::operator*( const distribution &other ) const
{
    auto my_fun = generator_function;
    auto other_fun = other.generator_function;
    return distribution( [my_fun, other_fun]() {
        return my_fun() * other_fun();
    } );
}

distribution &distribution::operator=( const distribution &other )
{
    generator_function = other.generator_function;
    return *this;
}

```


## base: 5e4a210:faction.cpp

commit 5e4a210adc3288fb87ab4f6f8402d69b10d43ed9 (2024-06-18): New Dynamic Faction Endings (#74126)
file: src/faction.cpp

### The change
```
diff --git a/src/faction.cpp b/src/faction.cpp
index ebe431d5be..337a90b00c 100644
--- a/src/faction.cpp
+++ b/src/faction.cpp
@@ -57,139 +57,179 @@ static std::vector<faction_template> all_templates;
 faction_template::faction_template()
 {
     likes_u = 0;
     respects_u = 0;
     trusts_u = 0;
     known_by_u = true;
     food_supply.calories = 0;
     wealth = 0;
     size = 0;
     power = 0;
     lone_wolf_faction = false;
     currency = itype_id::NULL_ID();
 }
 
 faction::faction( const faction_template &templ )
 {
     id = templ.id;
     // first init *all* members, than copy those from the template
     static_cast<faction_template &>( *this ) = templ;
 }
 
 void faction_template::load( const JsonObject &jsobj )
 {
     faction_template fac( jsobj );
     npc_factions::all_templates.emplace_back( fac );
 }
 
 void faction_template::check_consistency()
 {
     for( const faction_template &fac : npc_factions::all_templates ) {
-        for( const auto &epi : fac.epilogue_data ) {
-            if( !std::get<2>( epi ).is_valid() ) {
-                debugmsg( "There's no snippet with id %s", std::get<2>( epi ).str() );
+        for( const faction_epilogue_data &epi : fac.epilogue_data ) {
+            if( !epi.epilogue.is_valid() ) {
+                debugmsg( "There's no snippet with id %s", epi.epilogue.str() );
             }
         }
     }
 }
 
 void faction_template::reset()
 {
     npc_factions::all_templates.clear();
 }
 
 void faction_template::load_relations( const JsonObject &jsobj )
 {
     for( const JsonMember fac : jsobj.get_object( "relations" ) ) {
         JsonObject rel_jo = fac.get_object();
         std::bitset<npc_factions::rel_types> fac_relation( 0 );
         for( const auto &rel_flag : npc_factions::relation_strs ) {
             fac_relation.set( rel_flag.second, rel_jo.get_bool( rel_flag.first, false ) );
         }
         relations[fac.name()] = fac_relation;
     }
 }
 faction_price_rule faction_price_rules_reader::get_next( JsonValue &jv )
 {
     JsonObject jo = jv.get_object();
     faction_price_rule ret( icg_entry_reader::_part_get_next( jo ) );
     optional( jo, false, "markup", ret.markup, 1.0 );
     optional( jo, false, "premium", ret.premium, 1.0 );
     optional( jo, false, "fixed_adj", ret.fixed_adj, std::nullopt );
     optional( jo, false, "price", ret.price, std::nullopt );
     return ret;
 }
 
 faction_template::faction_template( const JsonObject &jsobj )
     : name( jsobj.get_string( "name" ) )
     , likes_u( jsobj.get_int( "likes_u" ) )
     , respects_u( jsobj.get_int( "respects_u" ) )
     , trusts_u( jsobj.get_int( "trusts_u", 0 ) )
     , known_by_u( jsobj.get_bool( "known_by_u" ) )
     , id( faction_id( jsobj.get_string( "id" ) ) )
     , size( jsobj.get_int( "size" ) )
     , power( jsobj.get_int( "power" ) )
     , food_supply()
     , wealth( jsobj.get_int( "wealth" ) )
 {
     jsobj.get_member( "description" ).read( desc );
     optional( jsobj, false, "consumes_food", consumes_food, false );
     optional( jsobj, false, "price_rules", price_rules, faction_price_rules_reader {} );
     jsobj.read( "fac_food_supply", food_supply, true );
     if( jsobj.has_string( "currency" ) ) {
         jsobj.read( "currency", currency, true );
         price_rules.emplace_back( currency, 1, 0 );
     } else {
         currency = itype_id::NULL_ID();
     }
     lone_wolf_faction = jsobj.get_bool( "lone_wolf_faction", false );
     load_relations( jsobj );
     mon_faction = mfaction_str_id( jsobj.get_string( "mon_faction", "human" ) );
-    for( const JsonObject jao : jsobj.get_array( "epilogues" ) ) {
-        epilogue_data.emplace( jao.get_int( "power_min", std::numeric_limits<int>::min() ),
-                               jao.get_int( "power_max", std::numeric_limits<int>::max() ),
-                               snippet_id( jao.get_string( "id", "epilogue_faction_default" ) ) );
-    }
+    optional( jsobj, false, "epilogues", epilogue_data );
 }
 
 std::string faction::describe() const
 {
     std::string ret = desc.translated();
     return ret;
 }
 
+void faction_power_spec::deserialize( const JsonObject &jo )
+{
+    mandatory( jo, false, "faction", faction );
+    optional( jo, false, "power_min", power_min );
+    optional( jo, false, "power_max", power_max );
+
+    if( !power_min.has_value() && !power_max.has_value() ) {
+        jo.throw_error( "Must have either a power_min or a power_max" );
+    }
+}
+
+void faction_epilogue_data::deserialize( const JsonObject &jo )
+{
+    optional( jo, false, "power_min", power_min );
+    optional( jo, false, "power_max", power_max );
+    optional( jo, false, "dynamic", dynamic_conditions );
+    mandatory( jo, false, "id", epilogue );
+}
+
+
+bool faction::check_relations( const std::vector<faction_power_spec> &faction_power_specs ) const
+{
+    if( faction_power_specs.empty() ) {
+        return true;
+    }
+    for( const faction_power_spec &spec : faction_power_specs ) {
+        if( spec.power_min.has_value() ) {
+            if( spec.faction->power < spec.power_min.value() ) {
+                return false;
+            }
+        }
+        if( spec.power_max.has_value() ) {
+            if( spec.faction->power >= spec.power_max.value() ) {
+                return false;
+            }
+        }
+    }
+    return true;
+}
+
+
 std::vector<std::string> faction::epilogue() const
 {
     std::vector<std::string> ret;
-    for( const std::tuple<int, int, snippet_id> &epilogue_entry : epilogue_data ) {
-        if( power >= std::get<0>( epilogue_entry ) && power < std::get<1>( epilogue_entry ) ) {
-            ret.emplace_back( std::get<2>( epilogue_entry )->translated() );
+    for( const faction_epilogue_data &epi : epilogue_data ) {
+        if( ( !epi.power_min.has_value() || power >= epi.power_min ) && ( !epi.power_max.has_value() ||
+                power < epi.power_max ) ) {
+            if( check_relations( epi.dynamic_conditions ) ) {
+                ret.emplace_back( epi.epilogue->translated() );
+            }
         }
     }
     return ret;
 }
 
 void faction::add_to_membership( const character_id &guy_id, const std::string &guy_name,
                                  const bool known )
 {
     members[guy_id] = std::make_pair( guy_name, known );
 }
 
 void faction::remove_member( const character_id &guy_id )
 {
     for( auto it = members.cbegin(), next_it = it; it != members.cend(); it = next_it ) {
         ++next_it;
         if( guy_id == it->first ) {
             members.erase( it );
             break;
         }
     }
     if( members.empty() ) {
         for( const faction_template &elem : npc_factions::all_templates ) {
             // This is a templated base faction - don't delete it, just leave it as zero members for now.
             // Only want to delete dynamically created factions.
             if( elem.id == id ) {
                 return;
             }
         }
         g->faction_manager_ptr->remove_faction( id );
     }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    faction_template fac( jsobj );
    npc_factions::all_templates.emplace_back( fac );
}

void faction_template::check_consistency()
{
    for( const faction_template &fac : npc_factions::all_templates ) {
        for( const faction_epilogue_data &epi : fac.epilogue_data ) {
            if( !epi.epilogue.is_valid() ) {
                debugmsg( "There's no snippet with id %s", epi.epilogue.str() );
            }
        }
    }

    : name( jsobj.get_string( "name" ) )
    , likes_u( jsobj.get_int( "likes_u" ) )
    , respects_u( jsobj.get_int( "respects_u" ) )
    , trusts_u( jsobj.get_int( "trusts_u", 0 ) )
    , known_by_u( jsobj.get_bool( "known_by_u" ) )
    , id( faction_id( jsobj.get_string( "id" ) ) )
    , size( jsobj.get_int( "size" ) )
    , power( jsobj.get_int( "power" ) )
    , food_supply()
    , wealth( jsobj.get_int( "wealth" ) )
{
    jsobj.get_member( "description" ).read( desc );
    optional( jsobj, false, "consumes_food", consumes_food, false );
    optional( jsobj, false, "price_rules", price_rules, faction_price_rules_reader {} );
    jsobj.read( "fac_food_supply", food_supply, true );
    if( jsobj.has_string( "currency" ) ) {
        jsobj.read( "currency", currency, true );
        price_rules.emplace_back( currency, 1, 0 );
    } else {
        currency = itype_id::NULL_ID();
    }
    lone_wolf_faction = jsobj.get_bool( "lone_wolf_faction", false );
    load_relations( jsobj );
    mon_faction = mfaction_str_id( jsobj.get_string( "mon_faction", "human" ) );
    optional( jsobj, false, "epilogues", epilogue_data );
}

```


## base: 60cfb0a:monster.cpp

commit 60cfb0aa33ab5781d2e2e8258f7c2e88bd396b18 (2021-08-29): Make monster::heal actually return amount healed (#51183)
file: src/monster.cpp

### The change
```
diff --git a/src/monster.cpp b/src/monster.cpp
index 59b31b85d5..1a1be47013 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -1745,61 +1745,61 @@ void monster::deal_damage_handle_type( const effect_source &source, const damage
                 // immunity
                 return;
             }
         case damage_type::PURE:
         // typeless damage, should always go through
         case damage_type::BIOLOGICAL:
         // internal damage, like from smoke or poison
         case damage_type::CUT:
         case damage_type::STAB:
         case damage_type::BULLET:
         case damage_type::HEAT:
         default:
             break;
     }
 
     Creature::deal_damage_handle_type( source, du,  bp, damage, pain );
 }
 
 int monster::heal( const int delta_hp, bool overheal )
 {
     const int maxhp = type->hp;
     if( delta_hp <= 0 || ( hp >= maxhp && !overheal ) ) {
         return 0;
     }
 
     const int old_hp = hp;
     hp += delta_hp;
     if( hp > maxhp && !overheal ) {
         hp = maxhp;
     }
-    return maxhp - old_hp;
+    return hp - old_hp;
 }
 
 void monster::set_hp( const int hp )
 {
     this->hp = hp;
 }
 
 void monster::apply_damage( Creature *source, bodypart_id /*bp*/, int dam,
                             const bool /*bypass_med*/ )
 {
     if( is_dead_state() ) {
         return;
     }
     hp -= dam;
     if( hp < 1 ) {
         set_killer( source );
     } else if( dam > 0 ) {
         process_trigger( mon_trigger::HURT, 1 + static_cast<int>( dam / 3 ) );
     }
 }
 
 void monster::die_in_explosion( Creature *source )
 {
     hp = -9999; // huge to trigger explosion and prevent corpse item
     die( source );
 }
 
 void monster::heal_bp( bodypart_id, int dam )
 {
     heal( dam );
@@ -3091,49 +3091,54 @@ void monster::on_unload()
     last_updated = calendar::turn;
 }
 
 void monster::on_load()
 {
     try_upgrade( false );
     try_reproduce();
     try_biosignature();
     if( has_flag( MF_MILKABLE ) ) {
         refill_udders();
     }
 
     const time_duration dt = calendar::turn - last_updated;
     last_updated = calendar::turn;
     if( dt <= 0_turns ) {
         return;
     }
     float regen = type->regenerates;
     if( regen <= 0 ) {
         if( has_flag( MF_REVIVES ) ) {
             regen = 0.02f * type->hp / to_turns<int>( 1_hours );
         } else if( made_of( material_id( "flesh" ) ) || made_of( material_id( "iflesh" ) ) ||
                    made_of( material_id( "veggy" ) ) ) {
             // Most living stuff here
             regen = 0.005f * type->hp / to_turns<int>( 1_hours );
         }
     }
     const int heal_amount = roll_remainder( regen * to_turns<int>( dt ) );
     const int healed = heal( heal_amount );
     int healed_speed = 0;
-    if( healed < heal_amount && get_speed_base() < type->speed ) {
-        int old_speed = get_speed_base();
-        set_speed_base( std::min( get_speed_base() + heal_amount - healed, type->speed ) );
+    if( get_speed_base() < type->speed ) {
+        const int old_speed = get_speed_base();
+        if( hp >= type->hp ) {
+            set_speed_base( type->speed );
+        } else {
+            const int speed_delta = std::max( healed * type->speed / type->hp, 1 );
+            set_speed_base( std::min( old_speed + speed_delta, type->speed ) );
+        }
         healed_speed = get_speed_base() - old_speed;
     }
 
     add_msg_debug( debugmode::DF_MONSTER, "on_load() by %s, %d turns, healed %d hp, %d speed",
                    name(), to_turns<int>( dt ), healed, healed_speed );
 }
 
 const pathfinding_settings &monster::get_pathfinding_settings() const
 {
     return type->path_settings;
 }
 
 std::set<tripoint> monster::get_path_avoid() const
 {
     return std::set<tripoint>();
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    point target( source.xy() + point( rng( -max_error, max_error ), rng( -max_error, max_error ) ) );
    // target_z will require some special check due to soil muffling sounds

    int wander_turns = volume * ( goodhearing ? 6 : 1 );
    // again, already following a more interesting sound
    if( wander_turns < wandf ) {
        return;
    }

```


## base: 4545b1f:item_pocket.cpp

commit 4545b1fa20fb3a54386062ed59042cad9b91d3b9 (2020-08-02): Do not stack sealed containers with unsealed ones
file: src/item_pocket.cpp

### The change
```
diff --git a/src/item_pocket.cpp b/src/item_pocket.cpp
index d2eea3817c..b20f751aaf 100644
--- a/src/item_pocket.cpp
+++ b/src/item_pocket.cpp
@@ -251,60 +251,63 @@ bool item_pocket::better_pocket( const item_pocket &rhs, const item &it ) const
     }
     if( data->ammo_restriction.empty() != rhs.data->ammo_restriction.empty() ) {
         // pockets restricted by ammo should try to get filled first
         return !rhs.data->ammo_restriction.empty();
     }
     if( data->flag_restriction.empty() != rhs.data->flag_restriction.empty() ) {
         // pockets restricted by flag should try to get filled first
         return !rhs.data->flag_restriction.empty();
     }
     if( it.is_comestible() && it.get_comestible()->spoils != 0_seconds ) {
         // a lower spoil multiplier is better
         return rhs.spoil_multiplier() < spoil_multiplier();
     }
     if( it.made_of( phase_id::SOLID ) ) {
         if( data->watertight != rhs.data->watertight ) {
             return !rhs.data->watertight;
         }
     }
     if( data->rigid != rhs.data->rigid ) {
         return rhs.data->rigid;
     }
     if( remaining_volume() == rhs.remaining_volume() ) {
         return rhs.obtain_cost( it ) < obtain_cost( it );
     }
     // we want the least amount of remaining volume
     return rhs.remaining_volume() < remaining_volume();
 }
 
 bool item_pocket::stacks_with( const item_pocket &rhs ) const
 {
+    if( _sealed != rhs._sealed ) {
+        return false;
+    }
     return ( empty() && rhs.empty() ) || std::equal( contents.begin(), contents.end(),
             rhs.contents.begin(), rhs.contents.end(),
     []( const item & a, const item & b ) {
         return a.charges == b.charges && a.stacks_with( b );
     } );
 }
 
 bool item_pocket::is_funnel_container( units::volume &bigger_than ) const
 {
     // should not be static, since after reloading some members of the item objects,
     // such as item types, may be invalidated.
     const std::vector<item> allowed_liquids{
         item( "water", calendar::turn_zero, 1 ),
         item( "water_acid", calendar::turn_zero, 1 ),
         item( "water_acid_weak", calendar::turn_zero, 1 )
     };
     if( !data->watertight ) {
         return false;
     }
     if( !resealable() && _sealed ) {
         return false;
     }
     for( const item &liquid : allowed_liquids ) {
         if( can_contain( liquid ).success() ) {
             bigger_than = remaining_volume();
             return true;
         }
     }
     return false;
 }

```


## base: 2ae9804:item_factory.cpp

commit 2ae980491fbd70d3a9b438c1c1dc59d43e7f70c1 (2020-11-08): Verify that items fit in their default containers
file: src/item_factory.cpp

### The change
```
diff --git a/src/item_factory.cpp b/src/item_factory.cpp
index 0b81a2b1da..3a588c0166 100644
--- a/src/item_factory.cpp
+++ b/src/item_factory.cpp
@@ -1176,63 +1176,68 @@ void Item_factory::check_definitions() const
 
         for( const material_id &mat_id : type->materials ) {
             if( mat_id.str() == "null" || !mat_id.is_valid() ) {
                 msg += string_format( "invalid material %s\n", mat_id.c_str() );
             }
         }
 
         if( type->sym.empty() ) {
             msg += "symbol not defined\n";
         } else if( utf8_width( type->sym ) != 1 ) {
             msg += "symbol must be exactly one console cell width\n";
         }
 
         for( const auto &_a : type->techniques ) {
             if( !_a.is_valid() ) {
                 msg += string_format( "unknown technique %s\n", _a.c_str() );
             }
         }
         if( !type->snippet_category.empty() ) {
             if( !SNIPPET.has_category( type->snippet_category ) ) {
                 msg += string_format( "item %s: snippet category %s without any snippets\n", type->id.c_str(),
                                       type->snippet_category.c_str() );
             }
         }
         for( const auto &q : type->qualities ) {
             if( !q.first.is_valid() ) {
                 msg += string_format( "item %s has unknown quality %s\n", type->id.c_str(),
                                       q.first.c_str() );
             }
         }
-        if( type->default_container && !has_template( *type->default_container ) ) {
-            if( !type->default_container->is_null() ) {
-                msg += string_format( "invalid container property %s\n", type->default_container->c_str() );
+        if( type->default_container && !type->default_container->is_null() ) {
+            if( has_template( *type->default_container ) ) {
+                // Spawn the item in its default container to generate an error
+                // if it doesn't fit.
+                item( type ).in_its_container();
+            } else {
+                msg += string_format( "invalid container property %s\n",
+                                      type->default_container->c_str() );
             }
         }
 
         for( const auto &e : type->emits ) {
             if( !e.is_valid() ) {
                 msg += string_format( "item %s has unknown emit source %s\n", type->id.c_str(), e.c_str() );
             }
         }
 
         for( const auto &f : type->faults ) {
             if( !f.is_valid() ) {
                 msg += string_format( "invalid item fault %s\n", f.c_str() );
             }
         }
 
         if( type->comestible ) {
             if( !type->comestible->tool.is_null() ) {
                 const itype *req_tool = find_template( type->comestible->tool );
                 if( !req_tool->tool ) {
                     msg += string_format( "invalid tool property %s\n", type->comestible->tool.c_str() );
                 }
             }
         }
         if( type->brewable ) {
             if( type->brewable->time < 1_turns ) {
                 msg += "brewable time is less than 1 turn\n";
             }
 
             if( type->brewable->results.empty() ) {
                 msg += "empty product list\n";

```


## base: 84b8d3f:advanced_inv.cpp

commit 84b8d3fc74e9595ab31b43481e40ba73d70ed7f0 (2019-11-28): Update advanced_inv.cpp
file: src/advanced_inv.cpp

### The change
```
diff --git a/src/advanced_inv.cpp b/src/advanced_inv.cpp
index bd2448b1bd..79a46e3779 100644
--- a/src/advanced_inv.cpp
+++ b/src/advanced_inv.cpp
@@ -303,65 +303,63 @@ void advanced_inventory::print_items( advanced_inventory_pane &pane, bool active
             units::volume maxvolume = 0_ml;
             auto &s = squares[pane.get_area()];
             if( pane.get_area() == AIM_CONTAINER && s.get_container( pane.in_vehicle() ) != nullptr ) {
                 maxvolume = s.get_container( pane.in_vehicle() )->get_container_capacity();
             } else if( pane.in_vehicle() ) {
                 maxvolume = s.veh->max_volume( s.vstor );
             } else {
                 maxvolume = g->m.max_volume( s.pos );
             }
             formatted_head = string_format( "%3.1f %s  %s/%s %s",
                                             convert_weight( s.weight ),
                                             weight_units(),
                                             format_volume( s.volume ),
                                             format_volume( maxvolume ),
                                             volume_units_abbr() );
         }
         mvwprintz( window, point( columns - 1 - utf8_width( formatted_head ), 4 ), norm, formatted_head );
     }
 
     //print header row and determine max item name length
     // Last printable column
     const int lastcol = columns - 2;
     const size_t name_startpos = compact ? 1 : 4;
     const size_t src_startpos = lastcol - 18;
     const size_t amt_startpos = lastcol - 15;
     const size_t weight_startpos = lastcol - 10;
     const size_t vol_startpos = lastcol - 4;
     // Default name length
     int max_name_length = amt_startpos - name_startpos - 1;
 
-    //~ Items list header. Table fields length without spaces: amt - 4, weight - 5, vol - 4.
-    // Header length type 1
+    //~ Items list header (length type 1). Table fields length without spaces: amt - 4, weight - 5, vol - 4.
     const int table_hdr_len1 = utf8_width( _( "amt weight vol" ) );
-    //~ Items list header. Table fields length without spaces: src - 2, amt - 4, weight - 5, vol - 4.
-    // Header length type 2
+    //~ Items list header (length type 2). Table fields length without spaces: src - 2, amt - 4, weight - 5, vol - 4.
     const int table_hdr_len2 = utf8_width( _( "src amt weight vol" ) );
 
     mvwprintz( window, point( compact ? 1 : 4, 5 ), c_light_gray, _( "Name (charges)" ) );
     if( pane.get_area() == AIM_ALL && !compact ) {
         mvwprintz( window, point( lastcol - table_hdr_len2 + 1, 5 ), c_light_gray,
                    _( "src amt weight vol" ) );
         // 1 for space
         max_name_length = src_startpos - name_startpos - 1;
     } else {
         mvwprintz( window, point( lastcol - table_hdr_len1 + 1, 5 ), c_light_gray, _( "amt weight vol" ) );
     }
 
     for( int i = page * itemsPerPage, x = 0 ; i < static_cast<int>( items.size() ) &&
          x < itemsPerPage ; i++, x++ ) {
         const auto &sitem = items[i];
         if( sitem.is_category_header() ) {
             mvwprintz( window, point( ( columns - utf8_width( sitem.name ) - 6 ) / 2, 6 + x ), c_cyan, "[%s]",
                        sitem.name );
             continue;
         }
         if( !sitem.is_item_entry() ) {
             // Empty entry at the bottom of a page.
             continue;
         }
         const auto &it = *sitem.items.front();
         const bool selected = active && index == i;
 
         nc_color thiscolor = active ? it.color_in_inventory() : norm;
         nc_color thiscolordark = c_dark_gray;
         nc_color print_color;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    std::string spaces( columns - 4, ' ' );

    nc_color norm = active ? c_white : c_dark_gray;

    //print inventory's current and total weight + volume
    if( pane.get_area() == AIM_INVENTORY || pane.get_area() == AIM_WORN ) {
        const double weight_carried = convert_weight( g->u.weight_carried() );
        const double weight_capacity = convert_weight( g->u.weight_capacity() );
        std::string volume_carried = format_volume( g->u.volume_carried() );
        std::string volume_capacity = format_volume( g->u.volume_capacity() );
        // align right, so calculate formatted head length
        const std::string formatted_head = string_format( "%.1f/%.1f %s  %s/%s %s",
                                           weight_carried, weight_capacity, weight_units(),
                                           volume_carried,
                                           volume_capacity,
                                           volume_units_abbr() );
        const int hrightcol = columns - 1 - utf8_width( formatted_head );
        nc_color color = weight_carried > weight_capacity ? c_red : c_light_green;
        mvwprintz( window, point( hrightcol, 4 ), color, "%.1f", weight_carried );
        wprintz( window, c_light_gray, "/%.1f %s  ", weight_capacity, weight_units() );
        color = g->u.volume_carried().value() > g->u.volume_capacity().value() ? c_red : c_light_green;
        wprintz( window, color, volume_carried );
        wprintz( window, c_light_gray, "/%s %s", volume_capacity, volume_units_abbr() );
    } else {
        //print square's current and total weight + volume
        std::string formatted_head;
        if( pane.get_area() == AIM_ALL ) {
            formatted_head = string_format( "%3.1f %s  %s %s",
                                            convert_weight( squares[pane.get_area()].weight ),
                                            weight_units(),
                                            format_volume( squares[pane.get_area()].volume ),
                                            volume_units_abbr() );
        } else {
            units::volume maxvolume = 0_ml;
            auto &s = squares[pane.get_area()];
            if( pane.get_area() == AIM_CONTAINER && s.get_container( pane.in_vehicle() ) != nullptr ) {
                maxvolume = s.get_container( pane.in_vehicle() )->get_container_capacity();
            } else if( pane.in_vehicle() ) {
                maxvolume = s.veh->max_volume( s.vstor );
            } else {
                maxvolume = g->m.max_volume( s.pos );
            }
            formatted_head = string_format( "%3.1f %s  %s/%s %s",
                                            convert_weight( s.weight ),
                                            weight_units(),
                                            format_volume( s.volume ),
                                            format_volume( maxvolume ),
                                            volume_units_abbr() );
        }
        mvwprintz( window, point( columns - 1 - utf8_width( formatted_head ), 4 ), norm, formatted_head );
    }

```


## base: 1eea751:game_inventory.cpp

commit 1eea751aa2cdb46f9c98c0b8e85ce1e3595a65b5 (2021-08-28): Allow changing player name (#51142)
file: src/game_inventory.cpp

### The change
```
diff --git a/src/game_inventory.cpp b/src/game_inventory.cpp
index d4673484a2..9ff759c63d 100644
--- a/src/game_inventory.cpp
+++ b/src/game_inventory.cpp
@@ -1433,62 +1433,62 @@ item_location game_menus::inv::ebookread( Character &you, item_location &ereader
     inv_s.clear_items();
     inv_s.add_contained_ebooks( ereader );
 
     if( inv_s.empty() ) {
         popup( none_message, PF_GET_KEY );
         return item_location();
     }
 
     item_location location = inv_s.execute();
 
     return location;
 }
 
 class steal_inventory_preset : public pickup_inventory_preset
 {
     public:
         steal_inventory_preset( const avatar &you, const Character &victim ) :
             pickup_inventory_preset( you ), victim( victim ) {}
 
         bool is_shown( const item_location &loc ) const override {
             return !victim.is_worn( *loc ) && &victim.weapon != &( *loc );
         }
 
     private:
         const Character &victim;
 };
 
 item_location game_menus::inv::steal( avatar &you, Character &victim )
 {
     return inv_internal( victim, steal_inventory_preset( you, victim ),
-                         string_format( _( "Steal from %s" ), victim.name ), -1,
-                         string_format( _( "%s's inventory is empty." ), victim.name ) );
+                         string_format( _( "Steal from %s" ), victim.get_name() ), -1,
+                         string_format( _( "%s's inventory is empty." ), victim.get_name() ) );
 }
 
 class weapon_inventory_preset: public inventory_selector_preset
 {
     public:
         explicit weapon_inventory_preset( const Character &you ) : you( you ) {
             append_cell( [ this ]( const item_location & loc ) {
                 if( !loc->is_gun() ) {
                     return std::string();
                 }
 
                 const int total_damage = loc->gun_damage( true ).total_damage();
 
                 if( loc->ammo_data() && loc->ammo_remaining() ) {
                     const int basic_damage = loc->gun_damage( false ).total_damage();
                     const damage_instance &damage = loc->ammo_data()->ammo->damage;
                     if( !damage.empty() ) {
                         const float ammo_mult = damage.damage_units.front().unconditional_damage_mult;
                         if( ammo_mult != 1.0f ) {
                             return string_format( "%s<color_light_gray>*</color>%s <color_light_gray>=</color> %s",
                                                   get_damage_string( basic_damage, true ),
                                                   get_damage_string( ammo_mult, true ),
                                                   get_damage_string( total_damage, true )
                                                 );
                         }
                     }
                     const int ammo_damage = damage.total_damage();
 
                     return string_format( "%s<color_light_gray>+</color>%s <color_light_gray>=</color> %s",
                                           get_damage_string( basic_damage, true ),


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return inv_internal( victim, steal_inventory_preset( you, victim ),
                         string_format( _( "Steal from %s" ), victim.get_name() ), -1,
                         string_format( _( "%s's inventory is empty." ), victim.get_name() ) );
}

class weapon_inventory_preset: public inventory_selector_preset
{
    public:
        explicit weapon_inventory_preset( const Character &you ) : you( you ) {
            append_cell( [ this ]( const item_location & loc ) {
                if( !loc->is_gun() ) {
                    return std::string();
                }

                const int total_damage = loc->gun_damage( true ).total_damage();

                if( loc->ammo_data() && loc->ammo_remaining() ) {
                    const int basic_damage = loc->gun_damage( false ).total_damage();
                    const damage_instance &damage = loc->ammo_data()->ammo->damage;
                    if( !damage.empty() ) {
                        const float ammo_mult = damage.damage_units.front().unconditional_damage_mult;
                        if( ammo_mult != 1.0f ) {
                            return string_format( "%s<color_light_gray>*</color>%s <color_light_gray>=</color> %s",
                                                  get_damage_string( basic_damage, true ),
                                                  get_damage_string( ammo_mult, true ),
                                                  get_damage_string( total_damage, true )
                                                );
                        }
                    }
                    const int ammo_damage = damage.total_damage();

                    return string_format( "%s<color_light_gray>+</color>%s <color_light_gray>=</color> %s",
                                          get_damage_string( basic_damage, true ),
                                          get_damage_string( ammo_damage, true ),
                                          get_damage_string( total_damage, true )
                                        );
                } else {
                    return get_damage_string( total_damage );
                }
            }, pgettext( "Shot as damage", "SHOT" ) );

            append_cell( [ this ]( const item_location & loc ) {
                return get_damage_string( loc->damage_melee( damage_type::BASH ) );
            }, _( "BASH" ) );

            append_cell( [ this ]( const item_location & loc ) {
                return get_damage_string( loc->damage_melee( damage_type::CUT ) );
            }, _( "CUT" ) );

            append_cell( [ this ]( const item_location & loc ) {
                return get_damage_string( loc->damage_melee( damage_type::STAB ) );
            }, _( "STAB" ) );

            append_cell( [ this ]( const item_location & loc ) {
                if( deals_melee_damage( *loc ) ) {
                    return good_bad_none( loc->type->m_to_hit );
                }
                return std::string();
            }, _( "MELEE" ) );

            append_cell( [ this ]( const item_location & loc ) {
                if( deals_melee_damage( *loc ) ) {
                    return string_format( "<color_yellow>%d</color>", this->you.attack_speed( *loc ) );
                }
                return std::string();
            }, _( "MOVES" ) );

            append_cell( [this]( const item_location & loc ) {
                return string_format( "<color_yellow>%d</color>",
                                      loc.obtain_cost( this->you ) + ( this->you.is_wielding( *loc.get_item() ) ? 0 :
                                              ( *loc.get_item() ).on_wield_cost( this->you ) ) );
            }, _( "WIELD COST" ) );
        }

```


## base: c199f2b:martialarts.cpp

commit c199f2b3388c44186848bbdaa6bd64faac66f77b (2023-03-21): Rework Judo's passive bonus, limbify recovering from being downed (#64083)
file: src/martialarts.cpp

### The change
```
diff --git a/src/martialarts.cpp b/src/martialarts.cpp
index 645077f639..fe7aa20a53 100644
--- a/src/martialarts.cpp
+++ b/src/martialarts.cpp
@@ -278,64 +278,65 @@ void ma_technique::load( const JsonObject &jo, const std::string &src )
 // Not implemented on purpose (martialart objects have no integer id)
 // int_id<T> string_id<mabuff>::id() const;
 
 /** @relates string_id */
 template<>
 const ma_technique &string_id<ma_technique>::obj() const
 {
     return ma_techniques.obj( *this );
 }
 
 /** @relates string_id */
 template<>
 bool string_id<ma_technique>::is_valid() const
 {
     return ma_techniques.is_valid( *this );
 }
 
 void ma_buff::load( const JsonObject &jo, const std::string &src )
 {
     mandatory( jo, was_loaded, "name", name );
     mandatory( jo, was_loaded, "description", description );
 
     optional( jo, was_loaded, "buff_duration", buff_duration, 2_turns );
     optional( jo, was_loaded, "max_stacks", max_stacks, 1 );
     optional( jo, was_loaded, "persists", persists, false );
 
     optional( jo, was_loaded, "bonus_dodges", dodges_bonus, 0 );
     optional( jo, was_loaded, "bonus_blocks", blocks_bonus, 0 );
 
     optional( jo, was_loaded, "quiet", quiet, false );
-    optional( jo, was_loaded, "throw_immune", throw_immune, false );
     optional( jo, was_loaded, "stealthy", stealthy, false );
     optional( jo, was_loaded, "melee_bash_damage_cap_bonus", melee_bash_damage_cap_bonus, false );
 
+    optional( jo, was_loaded, "flags", flags );
+
     reqs.load( jo, src );
     bonuses.load( jo );
 }
 
 // Not implemented on purpose (martialart objects have no integer id)
 // int_id<T> string_id<mabuff>::id() const;
 
 /** @relates string_id */
 template<>
 const ma_buff &string_id<ma_buff>::obj() const
 {
     return ma_buffs.obj( *this );
 }
 
 /** @relates string_id */
 template<>
 bool string_id<ma_buff>::is_valid() const
 {
     return ma_buffs.is_valid( *this );
 }
 
 void load_martial_art( const JsonObject &jo, const std::string &src )
 {
     martialarts.load( jo, src );
 }
 
 class ma_buff_reader : public generic_typed_reader<ma_buff_reader>
 {
     public:
         mabuff_id get_next( const JsonValue &jin ) const {
@@ -834,62 +835,60 @@ ma_technique::ma_technique()
     disarms = false; // like tec_disarm
     take_weapon = false; // disarms and equips weapon if hands are free
     dodge_counter = false; // like tec_grab
     block_counter = false; // like tec_counter
 
     // conditional
     downed_target = false;    // only works on downed enemies
     stunned_target = false;   // only works on stunned enemies
     wall_adjacent = false;    // only works near a wall
     human_target = false;     // only works on humanoid enemies
 
     needs_ammo = false;       // technique only works if the item is loaded with ammo
 
     miss_recovery = false; // reduces the total move cost of a miss by 50%, post stumble modifier
     grab_break = false; // allows grab_breaks, like tec_break
 }
 
 bool ma_technique::is_valid_character( const Character &u ) const
 {
     return reqs.is_valid_character( u );
 }
 
 ma_buff::ma_buff()
     : buff_duration( 1_turns )
 {
     max_stacks = 1; // total number of stacks this buff can have
 
     dodges_bonus = 0; // extra dodges, like karate
     blocks_bonus = 0; // extra blocks, like karate
 
-    throw_immune = false;
-
 }
 
 efftype_id ma_buff::get_effect_id() const
 {
     return efftype_id( std::string( "mabuff:" ) + id.str() );
 }
 
 const ma_buff *ma_buff::from_effect( const effect &eff )
 {
     const std::string &id = eff.get_effect_type()->id.str();
     // Same as in get_effect_id!
     if( id.compare( 0, 7, "mabuff:" ) != 0 ) {
         return nullptr;
     }
     return &mabuff_id( id.substr( 7 ) ).obj();
 }
 
 void ma_buff::apply_buff( Character &u ) const
 {
     u.add_effect( get_effect_id(), time_duration::from_turns( buff_duration ) );
 }
 
 bool ma_buff::is_valid_character( const Character &u ) const
 {
     return reqs.is_valid_character( u );
 }
 
 void ma_buff::apply_character( Character &u ) const
 {
     u.mod_num_dodges_bonus( dodges_bonus );
@@ -909,77 +908,83 @@ int ma_buff::dodge_bonus( const Character &u ) const
     return bonuses.get_flat( u, affected_stat::DODGE );
 }
 int ma_buff::block_bonus( const Character &u ) const
 {
     return bonuses.get_flat( u, affected_stat::BLOCK );
 }
 int ma_buff::arpen_bonus( const Character &u, damage_type dt ) const
 {
     return bonuses.get_flat( u, affected_stat::ARMOR_PENETRATION, dt );
 }
 int ma_buff::block_effectiveness_bonus( const Character &u ) const
 {
     return bonuses.get_flat( u, affected_stat::BLOCK_EFFECTIVENESS );
 }
 int ma_buff::speed_bonus( const Character &u ) const
 {
     return bonuses.get_flat( u, affected_stat::SPEED );
 }
 int ma_buff::armor_bonus( const Character &guy, damage_type dt ) const
 {
     return bonuses.get_flat( guy, affected_stat::ARMOR, dt );
 }
 float ma_buff::damage_bonus( const Character &u, damage_type dt ) const
 {
     return bonuses.get_flat( u, affected_stat::DAMAGE, dt );
 }
 float ma_buff::damage_mult( const Character &u, damage_type dt ) const
 {
     return bonuses.get_mult( u, affected_stat::DAMAGE, dt );
 }
-bool ma_buff::is_throw_immune() const
-{
-    return throw_immune;
-}
 bool ma_buff::is_melee_bash_damage_cap_bonus() const
 {
     return melee_bash_damage_cap_bonus;
 }
 bool ma_buff::is_quiet() const
 {
     return quiet;
 }
 bool ma_buff::is_stealthy() const
 {
     return stealthy;
 }
 
+bool ma_buff::has_flag( const json_character_flag &flag ) const
+{
+    for( const json_character_flag &q : flags ) {
+        if( q == flag ) {
+            return true;
+        }
+    }
+    return false;
+}
+
 bool ma_buff::can_melee() const
 {
     return melee_allowed;
 }
 
 std::string ma_buff::get_description( bool passive ) const
 {
     std::string dump;
     dump += string_format( _( "<bold>Buff technique:</bold> %s" ), name ) + "\n";
 
     std::string temp = bonuses.get_description();
     if( !temp.empty() ) {
         dump += string_format( _( "<bold>%s:</bold> " ),
                                n_gettext( "Bonus", "Bonus/stack", max_stacks ) ) + "\n" + temp;
     }
 
     dump += reqs.get_description( true );
 
     if( max_stacks > 1 ) {
         dump += string_format( _( "* Will <info>stack</info> up to <stat>%d</stat> times" ),
                                max_stacks ) + "\n";
     }
 
     const int turns = to_turns<int>( buff_duration );
     if( !passive && turns ) {
         dump += string_format( _( "* Will <info>last</info> for <stat>%d %s</stat>" ),
                                turns, n_gettext( "turn", "turns", turns ) ) + "\n";
     }
 
     if( dodges_bonus > 0 ) {
@@ -1655,65 +1660,67 @@ float Character::mabuff_damage_mult( damage_type type ) const
     return ret;
 }
 int Character::mabuff_damage_bonus( damage_type type ) const
 {
     int ret = 0;
     accumulate_ma_buff_effects( *effects, [&ret, type, this]( const ma_buff & b, const effect & d ) {
         ret += d.get_intensity() * b.damage_bonus( *this, type );
     } );
     return ret;
 }
 int Character::mabuff_attack_cost_penalty() const
 {
     int ret = 0;
     accumulate_ma_buff_effects( *effects, [&ret, this]( const ma_buff & b, const effect & d ) {
         ret += d.get_intensity() * b.bonuses.get_flat( *this, affected_stat::MOVE_COST );
     } );
     return ret;
 }
 float Character::mabuff_attack_cost_mult() const
 {
     float ret = 1.0f;
     accumulate_ma_buff_effects( *effects, [&ret, this]( const ma_buff & b, const effect & d ) {
         // This is correct, so that a 20% buff (1.2) plus a 20% buff (1.2)
         // becomes 1.4 instead of 2.4 (which would be a 240% buff)
         ret *= d.get_intensity() * ( b.bonuses.get_mult( *this,
                                      affected_stat::MOVE_COST ) - 1 ) + 1;
     } );
     return ret;
 }
 
-bool Character::is_throw_immune() const
+int Character::count_mabuff_flag( const json_character_flag &flag ) const
 {
-    return search_ma_buff_effect( *effects, []( const ma_buff & b, const effect & ) {
-        return b.is_throw_immune();
+    int ret = 0;
+    accumulate_ma_buff_effects( *effects, [&ret, flag]( const ma_buff & b, const effect & ) {
+        ret += b.has_flag( flag );
     } );
+    return ret;
 }
 bool Character::is_melee_bash_damage_cap_bonus() const
 {
     return search_ma_buff_effect( *effects, []( const ma_buff & b, const effect & ) {
         return b.is_melee_bash_damage_cap_bonus();
     } );
 }
 bool Character::is_quiet() const
 {
     return search_ma_buff_effect( *effects, []( const ma_buff & b, const effect & ) {
         return b.is_quiet();
     } );
 }
 bool Character::is_stealthy() const
 {
     return search_ma_buff_effect( *effects, []( const ma_buff & b, const effect & ) {
         return b.is_stealthy();
     } );
 }
 
 bool Character::can_melee() const
 {
     return search_ma_buff_effect( *effects, []( const ma_buff & b, const effect & ) {
         return b.can_melee();
     } );
 }
 
 bool Character::has_mabuff( const mabuff_id &id ) const
 {
     return search_ma_buff_effect( *effects, [&id]( const ma_buff & b, const effect & ) {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return efftype_id( std::string( "mabuff:" ) + id.str() );
}

const ma_buff *ma_buff::from_effect( const effect &eff )
{
    const std::string &id = eff.get_effect_type()->id.str();
    // Same as in get_effect_id!
    if( id.compare( 0, 7, "mabuff:" ) != 0 ) {
        return nullptr;
    }

```


## base: 31ccd41:monattack.cpp

commit 31ccd4144bc7d189cc7438e3721a0273606e0446 (2013-05-01): Made physical specials use melee skill (bite/tentacles)
file: monattack.cpp

### The change
```
diff --git a/monattack.cpp b/monattack.cpp
index 0581bca65f..c4d54223d6 100644
--- a/monattack.cpp
+++ b/monattack.cpp
@@ -842,61 +842,61 @@ void mattack::dogthing(game *g, monster *z)
  g->add_msg("The %s's head explodes in a mass of roiling tentacles!",
             z->name().c_str());
 
  for (int x = z->posx - 2; x <= z->posx + 2; x++) {
   for (int y = z->posy - 2; y <= z->posy + 2; y++) {
    if (rng(0, 2) >= rl_dist(z->posx, z->posy, x, y))
     g->m.add_field(g, x, y, fd_blood, 2);
   }
  }
 
  z->friendly = 0;
  z->poly(g->mtypes[mon_headless_dog_thing]);
 }
 
 void mattack::tentacle(game *g, monster *z)
 {
  int t;
  if (!g->sees_u(z->posx, z->posy, t))
   return;
 
  g->add_msg("The %s lashes its tentacle at you!", z->name().c_str());
  z->moves -= 100;
  z->sp_timeout = z->type->sp_freq;	// Reset timer
 
  std::vector<point> line = line_to(z->posx, z->posy, g->u.posx, g->u.posy, t);
  for (int i = 0; i < line.size(); i++) {
   int tmpdam = 20;
   g->m.shoot(g, line[i].x, line[i].y, tmpdam, true, 0);
  }
 
- if (rng(0, 20) > g->u.dodge(g) || one_in(g->u.dodge(g))) {
+ if (z->type->melee_skill * 10 > g->u.dodge(g) || one_in(g->u.dodge(g))) {
   body_part hit = random_body_part();
   int dam = rng(10, 20), side = rng(0, 1);
   g->add_msg("Your %s is hit for %d damage!", body_part_name(hit, side).c_str(),
             dam);
   g->u.hit(g, hit, side, dam, 0);
   return;
  }
  g->add_msg("You dodge it!");
 }
 
 void mattack::vortex(game *g, monster *z)
 {
 // Make sure that the player's butchering is interrupted!
  if (g->u.activity.type == ACT_BUTCHER &&
      rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) <= 2) {
   g->add_msg("The buffeting winds interrupt your butchering!");
   g->u.activity.type = ACT_NULL;
  }
 // Moves are NOT used up by this attack, as it is "passive"
  z->sp_timeout = z->type->sp_freq;
 // Before anything else, smash terrain!
  for (int x = z->posx - 2; x <= z->posx + 2; x++) {
   for (int y = z->posx - 2; y <= z->posy + 2; y++) {
    if (x == z->posx && y == z->posy) // Don't throw us!
     y++;
    std::string sound;
    g->m.bash(x, y, 14, sound);
    g->sound(x, y, 8, sound);
   }
  }
@@ -1353,44 +1353,44 @@ void mattack::breathe(game *g, monster *z)
    }
   }
  }
  if (!able)
   return;
 
  std::vector<point> valid;
  for (int x = z->posx - 1; x <= z->posx + 1; x++) {
   for (int y = z->posy - 1; y <= z->posy + 1; y++) {
    if (g->is_empty(x, y))
     valid.push_back( point(x, y) );
   }
  }
 
  if (!valid.empty()) {
   point place = valid[ rng(0, valid.size() - 1) ];
   monster spawned(g->mtypes[mon_breather]);
   spawned.sp_timeout = 12;
   spawned.spawn(place.x, place.y);
   g->z.push_back(spawned);
  }
 }
 
 void mattack::bite(game *g, monster *z)
 {
  if (rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) > 1)
   return;
  z->sp_timeout = z->type->sp_freq;	// Reset timer
  g->add_msg("The %s lunges forward attempting to bite you!", z->name().c_str());
  z->moves -= 100;
- if (rng(0, 20) > g->u.dodge(g) || one_in(g->u.dodge(g))) {
+ if (z->type->melee_skill * 10 > g->u.dodge(g) || one_in(g->u.dodge(g))) {
   body_part hit = random_body_part();
   int dam = rng(5, 10), side = rng(0, 1);
   g->add_msg("Your %s is bitten for %d damage!", body_part_name(hit, side).c_str(),
              dam);
   g->u.hit(g, hit, side, dam, 0);
   if(one_in(10)){
    g->u.add_disease(DI_BITE, 3600, g);
   }
   return;
  }
   g->add_msg("You dodge it!");
 }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    monster blob(g->mtypes[mon_blob_small]);
    blob.spawn(z->posx + i, z->posy + j);
    blob.speed = z->speed - rng(30, 60);
    blob.hp = blob.speed;
    g->z.push_back(blob);
   }
  }
  if (didit) {	// We did SOMEthing.
   if (z->type->id == mon_blob && z->speed <= 50)	// We shrank!
    z->poly(g->mtypes[mon_blob]);
   z->moves = -500;
   z->sp_timeout = z->type->sp_freq;	// Reset timer
   return;
  }
 }
}

void mattack::dogthing(game *g, monster *z)
{
 if (!one_in(3) || !g->u_see(z))
  return;

 g->add_msg("The %s's head explodes in a mass of roiling tentacles!",
            z->name().c_str());

 for (int x = z->posx - 2; x <= z->posx + 2; x++) {
  for (int y = z->posy - 2; y <= z->posy + 2; y++) {
   if (rng(0, 2) >= rl_dist(z->posx, z->posy, x, y))
    g->m.add_field(g, x, y, fd_blood, 2);
  }
 }

 z->friendly = 0;
 z->poly(g->mtypes[mon_headless_dog_thing]);
}

void mattack::tentacle(game *g, monster *z)
{
 int t;
 if (!g->sees_u(z->posx, z->posy, t))
  return;

 g->add_msg("The %s lashes its tentacle at you!", z->name().c_str());
 z->moves -= 100;
 z->sp_timeout = z->type->sp_freq;	// Reset timer

 std::vector<point> line = line_to(z->posx, z->posy, g->u.posx, g->u.posy, t);
 for (int i = 0; i < line.size(); i++) {
  int tmpdam = 20;
  g->m.shoot(g, line[i].x, line[i].y, tmpdam, true, 0);
 }

 if (z->type->melee_skill * 10 > g->u.dodge(g) || one_in(g->u.dodge(g))) {
  body_part hit = random_body_part();
  int dam = rng(10, 20), side = rng(0, 1);
  g->add_msg("Your %s is hit for %d damage!", body_part_name(hit, side).c_str(),
            dam);
  g->u.hit(g, hit, side, dam, 0);
  return;
 }
 g->add_msg("You dodge it!");
}

void mattack::vortex(game *g, monster *z)
{
// Make sure that the player's butchering is interrupted!
 if (g->u.activity.type == ACT_BUTCHER &&
     rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) <= 2) {
  g->add_msg("The buffeting winds interrupt your butchering!");
  g->u.activity.type = ACT_NULL;
 }
// Moves are NOT used up by this attack, as it is "passive"
 z->sp_timeout = z->type->sp_freq;
// Before anything else, smash terrain!
 for (int x = z->posx - 2; x <= z->posx + 2; x++) {
  for (int y = z->posx - 2; y <= z->posy + 2; y++) {
   if (x == z->posx && y == z->posy) // Don't throw us!
    y++;
   std::string sound;
   g->m.bash(x, y, 14, sound);
   g->sound(x, y, 8, sound);
  }
 }
 for (int x = z->posx - 2; x <= z->posx + 2; x++) {
  for (int y = z->posx - 2; y <= z->posy + 2; y++) {
   if (x == z->posx && y == z->posy) // Don't throw us!
    y++;
   std::vector<point> from_monster = line_to(z->posx, z->posy, x, y, 0);
   while (!g->m.i_at(x, y).empty()) {
    item thrown = g->m.i_at(x, y)[0];
    g->m.i_rem(x, y, 0);
    int distance = 5 - (thrown.weight() / 15);
    if (distance > 0) {
     int dam = thrown.weight() / double(3 + double(thrown.volume() / 6));
     std::vector<point> traj = continue_line(from_monster, distance);
     for (int i = 0; i < traj.size() && dam > 0; i++) {
      g->m.shoot(g, traj[i].x, traj[i].y, dam, false, 0);
      int mondex = g->mon_at(traj[i].x, traj[i].y);
      if (mondex != -1) {
       if (g->z[mondex].hurt(dam))
        g->kill_mon(mondex, (z->friendly != 0));
       dam = 0;
      }
      if (g->m.move_cost(traj[i].x, traj[i].y) == 0) {
       dam = 0;
       i--;
      } else if (traj[i].x == g->u.posx && traj[i].y == g->u.posy) {
       body_part hit = random_body_part();
       int side = rng(0, 1);
       g->add_msg("A %s hits your %s for %d damage!", thrown.tname().c_str(),
                  body_part_name(hit, side).c_str(), dam);
       g->u.hit(g, hit, side, dam, 0);
       dam = 0;
      }
// TODO: Hit NPCs
      if (dam == 0 || i == traj.size() - 1) {
       if (thrown.made_of(GLASS)) {
        if (g->u_see(traj[i].x, traj[i].y))
         g->add_msg("The %s shatters!", thrown.tname().c_str());
        for (int n = 0; n < thrown.contents.size(); n++)
         g->m.add_item(traj[i].x, traj[i].y, thrown.contents[n]);
        g->sound(traj[i].x, traj[i].y, 16, "glass breaking!");
       } else
        g->m.add_item(traj[i].x, traj[i].y, thrown);
      }
     }
    } // Done throwing item

  monster spawned(g->mtypes[mon_breather]);
  spawned.sp_timeout = 12;
  spawned.spawn(place.x, place.y);
  g->z.push_back(spawned);
 }
}

void mattack::bite(game *g, monster *z)
{
 if (rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) > 1)
  return;
 z->sp_timeout = z->type->sp_freq;	// Reset timer
 g->add_msg("The %s lunges forward attempting to bite you!", z->name().c_str());
 z->moves -= 100;
 if (z->type->melee_skill * 10 > g->u.dodge(g) || one_in(g->u.dodge(g))) {
  body_part hit = random_body_part();
  int dam = rng(5, 10), side = rng(0, 1);
  g->add_msg("Your %s is bitten for %d damage!", body_part_name(hit, side).c_str(),
             dam);
  g->u.hit(g, hit, side, dam, 0);
  if(one_in(10)){
   g->u.add_disease(DI_BITE, 3600, g);
  }

```


## base: 3c0a6ea:npc.cpp

commit 3c0a6ea729527f1a2ee213d5fc3c8c3ea12fb1e9 (2021-02-06): Changed text order in Check Opinion menu (#47245)
file: src/npc.cpp

### The change
```
diff --git a/src/npc.cpp b/src/npc.cpp
index 0c2fecf705..58b61210bb 100644
--- a/src/npc.cpp
+++ b/src/npc.cpp
@@ -2360,131 +2360,133 @@ int npc::print_info( const catacurses::window &w, int line, int vLines, int colu
     // 3 perception and 3 distance would see all mutations - cap 0
     // 3 perception and 15 distance - cap 5, some mutations visible
     // 3 perception and 20 distance would be barely able to discern huge antlers on a person - cap 10
     const int per = player_character.get_per();
     const int dist = rl_dist( player_character.pos(), pos() );
     int visibility_cap;
     if( per <= 1 ) {
         visibility_cap = INT_MAX;
     } else {
         visibility_cap = std::round( dist * dist / 20.0 / ( per - 1 ) );
     }
 
     const std::string trait_str = visible_mutations( visibility_cap );
     if( !trait_str.empty() ) {
         std::vector<std::string> trait_lines = foldstring( _( "Traits: " ) + trait_str, iWidth );
         int trait_numlines = trait_lines.size();
         for( int i = 0; i < trait_numlines && line < last_line; i++ ) {
             if( line + 1 == last_line ) {
                 trait_lines[i].append( "…" );
             }
             trim_and_print( w, point( column, line++ ), iWidth, c_light_gray, trait_lines[i] );
         }
     }
 
     return line;
 }
 
 std::string npc::opinion_text() const
 {
     std::string ret;
+    std::string desc;
+
     if( op_of_u.trust <= -10 ) {
-        ret += _( "Completely untrusting" );
+        desc = _( "Completely untrusting" );
     } else if( op_of_u.trust <= -6 ) {
-        ret += _( "Very untrusting" );
+        desc = _( "Very untrusting" );
     } else if( op_of_u.trust <= -3 ) {
-        ret += _( "Untrusting" );
+        desc = _( "Untrusting" );
     } else if( op_of_u.trust <= 2 ) {
-        ret += _( "Uneasy" );
+        desc = _( "Uneasy" );
     } else if( op_of_u.trust <= 4 ) {
-        ret += _( "Trusting" );
+        desc = _( "Trusting" );
     } else if( op_of_u.trust < 10 ) {
-        ret += _( "Very trusting" );
+        desc = _( "Very trusting" );
     } else {
-        ret += _( "Completely trusting" );
+        desc = _( "Completely trusting" );
     }
 
-    ret += string_format( _( " (Trust: %d); " ), op_of_u.trust );
+    ret += string_format( _( "Trust: %d (%s);\n" ), op_of_u.trust, desc );
 
     if( op_of_u.fear <= -10 ) {
-        ret += _( "Thinks you're laughably harmless" );
+        desc = _( "Thinks you're laughably harmless" );
     } else if( op_of_u.fear <= -6 ) {
-        ret += _( "Thinks you're harmless" );
+        desc = _( "Thinks you're harmless" );
     } else if( op_of_u.fear <= -3 ) {
-        ret += _( "Unafraid" );
+        desc = _( "Unafraid" );
     } else if( op_of_u.fear <= 2 ) {
-        ret += _( "Wary" );
+        desc = _( "Wary" );
     } else if( op_of_u.fear <= 5 ) {
-        ret += _( "Afraid" );
+        desc = _( "Afraid" );
     } else if( op_of_u.fear < 10 ) {
-        ret += _( "Very afraid" );
+        desc = _( "Very afraid" );
     } else {
-        ret += _( "Terrified" );
+        desc = _( "Terrified" );
     }
 
-    ret += string_format( _( " (Fear: %d); " ), op_of_u.fear );
+    ret += string_format( _( "Fear: %d (%s);\n" ), op_of_u.fear, desc );
 
     if( op_of_u.value <= -10 ) {
-        ret += _( "Considers you a major liability" );
+        desc = _( "Considers you a major liability" );
     } else if( op_of_u.value <= -6 ) {
-        ret += _( "Considers you a burden" );
+        desc = _( "Considers you a burden" );
     } else if( op_of_u.value <= -3 ) {
-        ret += _( "Considers you an annoyance" );
+        desc = _( "Considers you an annoyance" );
     } else if( op_of_u.value <= 2 ) {
-        ret += _( "Doesn't care about you" );
+        desc = _( "Doesn't care about you" );
     } else if( op_of_u.value <= 5 ) {
-        ret += _( "Values your presence" );
+        desc = _( "Values your presence" );
     } else if( op_of_u.value < 10 ) {
-        ret += _( "Treasures you" );
+        desc = _( "Treasures you" );
     } else {
-        ret += _( "Best Friends Forever!" );
+        desc = _( "Best Friends Forever!" );
     }
 
-    ret += string_format( _( " (Value: %d); " ), op_of_u.value );
+    ret += string_format( _( "Value: %d (%s);\n" ), op_of_u.value, desc );
 
     if( op_of_u.anger <= -10 ) {
-        ret += _( "You can do no wrong!" );
+        desc = _( "You can do no wrong!" );
     } else if( op_of_u.anger <= -6 ) {
-        ret += _( "You're good people" );
+        desc = _( "You're good people" );
     } else if( op_of_u.anger <= -3 ) {
-        ret += _( "Thinks well of you" );
+        desc = _( "Thinks well of you" );
     } else if( op_of_u.anger <= 2 ) {
-        ret += _( "Ambivalent" );
+        desc = _( "Ambivalent" );
     } else if( op_of_u.anger <= 5 ) {
-        ret += _( "Pissed off" );
+        desc = _( "Pissed off" );
     } else if( op_of_u.anger < 10 ) {
-        ret += _( "Angry" );
+        desc = _( "Angry" );
     } else {
-        ret += _( "About to kill you" );
+        desc = _( "About to kill you" );
     }
 
-    ret += string_format( _( " (Anger: %d)" ), op_of_u.anger );
+    ret += string_format( _( "Anger: %d (%s)." ), op_of_u.anger, desc );
 
     return ret;
 }
 
 static void maybe_shift( cata::optional<tripoint> &pos, const point &d )
 {
     if( pos ) {
         *pos += d;
     }
 }
 
 static void maybe_shift( tripoint &pos, const point &d )
 {
     if( pos != tripoint_min ) {
         pos += d;
     }
 }
 
 void npc::shift( const point &s )
 {
     const point shift = sm_to_ms_copy( s );
 
     setpos( pos() - shift );
 
     maybe_shift( wanted_item_pos, point( -shift.x, -shift.y ) );
     maybe_shift( last_player_seen_pos, point( -shift.x, -shift.y ) );
     maybe_shift( pulp_location, point( -shift.x, -shift.y ) );
     path.clear();
 }
 

```


## base: ca62787:action.cpp

commit ca627879da76b0ca5e43b882faac6ccba52f6452 (2020-01-04): Add reload wielded keybinding (#36658)
file: src/action.cpp

### The change
```
diff --git a/src/action.cpp b/src/action.cpp
index f266b0bcd0..d1c77e7e39 100644
--- a/src/action.cpp
+++ b/src/action.cpp
@@ -200,60 +200,62 @@ std::string action_ident( action_id act )
         case ACTION_LOOT:
             return "loot";
         case ACTION_INVENTORY:
             return "inventory";
         case ACTION_COMPARE:
             return "compare";
         case ACTION_ORGANIZE:
             return "organize";
         case ACTION_USE:
             return "apply";
         case ACTION_USE_WIELDED:
             return "apply_wielded";
         case ACTION_WEAR:
             return "wear";
         case ACTION_TAKE_OFF:
             return "take_off";
         case ACTION_EAT:
             return "eat";
         case ACTION_OPEN_CONSUME:
             return "open_consume";
         case ACTION_READ:
             return "read";
         case ACTION_WIELD:
             return "wield";
         case ACTION_PICK_STYLE:
             return "pick_style";
         case ACTION_RELOAD_ITEM:
             return "reload_item";
         case ACTION_RELOAD_WEAPON:
             return "reload_weapon";
+        case ACTION_RELOAD_WIELDED:
+            return "reload_wielded";
         case ACTION_UNLOAD:
             return "unload";
         case ACTION_MEND:
             return "mend";
         case ACTION_THROW:
             return "throw";
         case ACTION_FIRE:
             return "fire";
         case ACTION_FIRE_BURST:
             return "fire_burst";
         case ACTION_CAST_SPELL:
             return "cast_spell";
         case ACTION_SELECT_FIRE_MODE:
             return "select_fire_mode";
         case ACTION_DROP:
             return "drop";
         case ACTION_DIR_DROP:
             return "drop_adj";
         case ACTION_BIONICS:
             return "bionics";
         case ACTION_MUTATIONS:
             return "mutations";
         case ACTION_SORT_ARMOR:
             return "sort_armor";
         case ACTION_WAIT:
             return "wait";
         case ACTION_CRAFT:
             return "craft";
         case ACTION_RECRAFT:
             return "recraft";
@@ -833,60 +835,61 @@ action_id handle_action_menu()
             REGISTER_ACTION( ACTION_DISPLAY_SCENT_TYPE );
             REGISTER_ACTION( ACTION_DISPLAY_TEMPERATURE );
             REGISTER_ACTION( ACTION_DISPLAY_VEHICLE_AI );
             REGISTER_ACTION( ACTION_DISPLAY_VISIBILITY );
             REGISTER_ACTION( ACTION_DISPLAY_LIGHTING );
             REGISTER_ACTION( ACTION_DISPLAY_RADIATION );
             REGISTER_ACTION( ACTION_TOGGLE_DEBUG_MODE );
         } else if( category == _( "Interact" ) ) {
             REGISTER_ACTION( ACTION_EXAMINE );
             REGISTER_ACTION( ACTION_SMASH );
             REGISTER_ACTION( ACTION_MOVE_DOWN );
             REGISTER_ACTION( ACTION_MOVE_UP );
             REGISTER_ACTION( ACTION_OPEN );
             REGISTER_ACTION( ACTION_CLOSE );
             REGISTER_ACTION( ACTION_CHAT );
             REGISTER_ACTION( ACTION_PICKUP );
             REGISTER_ACTION( ACTION_PICKUP_FEET );
             REGISTER_ACTION( ACTION_GRAB );
             REGISTER_ACTION( ACTION_HAUL );
             REGISTER_ACTION( ACTION_BUTCHER );
             REGISTER_ACTION( ACTION_LOOT );
         } else if( category == _( "Combat" ) ) {
             REGISTER_ACTION( ACTION_CYCLE_MOVE );
             REGISTER_ACTION( ACTION_RESET_MOVE );
             REGISTER_ACTION( ACTION_TOGGLE_RUN );
             REGISTER_ACTION( ACTION_TOGGLE_CROUCH );
             REGISTER_ACTION( ACTION_OPEN_MOVEMENT );
             REGISTER_ACTION( ACTION_FIRE );
             REGISTER_ACTION( ACTION_RELOAD_ITEM );
             REGISTER_ACTION( ACTION_RELOAD_WEAPON );
+            REGISTER_ACTION( ACTION_RELOAD_WIELDED );
             REGISTER_ACTION( ACTION_CAST_SPELL );
             REGISTER_ACTION( ACTION_SELECT_FIRE_MODE );
             REGISTER_ACTION( ACTION_THROW );
             REGISTER_ACTION( ACTION_FIRE_BURST );
             REGISTER_ACTION( ACTION_PICK_STYLE );
             REGISTER_ACTION( ACTION_TOGGLE_AUTO_TRAVEL_MODE );
             REGISTER_ACTION( ACTION_TOGGLE_SAFEMODE );
             REGISTER_ACTION( ACTION_TOGGLE_AUTOSAFE );
             REGISTER_ACTION( ACTION_IGNORE_ENEMY );
             REGISTER_ACTION( ACTION_TOGGLE_AUTO_FEATURES );
             REGISTER_ACTION( ACTION_TOGGLE_AUTO_PULP_BUTCHER );
             REGISTER_ACTION( ACTION_TOGGLE_AUTO_MINING );
             REGISTER_ACTION( ACTION_TOGGLE_AUTO_FORAGING );
         } else if( category == _( "Craft" ) ) {
             REGISTER_ACTION( ACTION_CRAFT );
             REGISTER_ACTION( ACTION_RECRAFT );
             REGISTER_ACTION( ACTION_LONGCRAFT );
             REGISTER_ACTION( ACTION_CONSTRUCT );
             REGISTER_ACTION( ACTION_DISASSEMBLE );
         } else if( category == _( "Info" ) ) {
             REGISTER_ACTION( ACTION_PL_INFO );
             REGISTER_ACTION( ACTION_MISSIONS );
             REGISTER_ACTION( ACTION_SCORES );
             REGISTER_ACTION( ACTION_FACTIONS );
             REGISTER_ACTION( ACTION_MORALE );
             REGISTER_ACTION( ACTION_MESSAGES );
         } else if( category == _( "Misc" ) ) {
             REGISTER_ACTION( ACTION_WAIT );
             REGISTER_ACTION( ACTION_SLEEP );
             REGISTER_ACTION( ACTION_BIONICS );


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

std::string action_ident( action_id act )
{
    switch( act ) {
        case ACTION_PAUSE:
            return "pause";
        case ACTION_TIMEOUT:
            return "TIMEOUT";
        case ACTION_MOVE_N:
            return "UP";
        case ACTION_MOVE_NE:
            return "RIGHTUP";
        case ACTION_MOVE_E:
            return "RIGHT";
        case ACTION_MOVE_SE:
            return "RIGHTDOWN";
        case ACTION_MOVE_S:
            return "DOWN";
        case ACTION_MOVE_SW:
            return "LEFTDOWN";
        case ACTION_MOVE_W:
            return "LEFT";
        case ACTION_MOVE_NW:
            return "LEFTUP";
        case ACTION_MOVE_DOWN:
            return "LEVEL_DOWN";
        case ACTION_MOVE_UP:
            return "LEVEL_UP";
        case ACTION_TOGGLE_MAP_MEMORY:
            return "toggle_map_memory";
        case ACTION_CENTER:
            return "center";
        case ACTION_SHIFT_N:
            return "shift_n";
        case ACTION_SHIFT_NE:
            return "shift_ne";
        case ACTION_SHIFT_E:
            return "shift_e";
        case ACTION_SHIFT_SE:
            return "shift_se";
        case ACTION_SHIFT_S:
            return "shift_s";
        case ACTION_SHIFT_SW:
            return "shift_sw";
        case ACTION_SHIFT_W:
            return "shift_w";
        case ACTION_SHIFT_NW:
            return "shift_nw";
        case ACTION_CYCLE_MOVE:
            return "cycle_move";
        case ACTION_RESET_MOVE:
            return "reset_move";
        case ACTION_TOGGLE_RUN:
            return "toggle_run";
        case ACTION_TOGGLE_CROUCH:
            return "toggle_crouch";
        case ACTION_OPEN_MOVEMENT:
            return "open_movement";
        case ACTION_OPEN:
            return "open";
        case ACTION_CLOSE:
            return "close";
        case ACTION_SMASH:
            return "smash";
        case ACTION_EXAMINE:
            return "examine";
        case ACTION_ADVANCEDINV:
            return "advinv";
        case ACTION_PICKUP:
            return "pickup";
        case ACTION_PICKUP_FEET:
            return "pickup_feet";
        case ACTION_GRAB:
            return "grab";
        case ACTION_HAUL:
            return "haul";
        case ACTION_BUTCHER:
            return "butcher";
        case ACTION_CHAT:
            return "chat";
        case ACTION_LOOK:
            return "look";
        case ACTION_PEEK:
            return "peek";
        case ACTION_LIST_ITEMS:
            return "listitems";
        case ACTION_ZONES:
            return "zones";
        case ACTION_LOOT:
            return "loot";
        case ACTION_INVENTORY:
            return "inventory";
        case ACTION_COMPARE:
            return "compare";
        case ACTION_ORGANIZE:
            return "organize";
        case ACTION_USE:
            return "apply";
        case ACTION_USE_WIELDED:
            return "apply_wielded";
        case ACTION_WEAR:
            return "wear";
        case ACTION_TAKE_OFF:
            return "take_off";
        case ACTION_EAT:
            return "eat";
        case ACTION_OPEN_CONSUME:
            return "open_consume";
        case ACTION_READ:
            return "read";
        case ACTION_WIELD:
            return "wield";
        case ACTION_PICK_STYLE:
            return "pick_style";
        case ACTION_RELOAD_ITEM:
            return "reload_item";
        case ACTION_RELOAD_WEAPON:
            return "reload_weapon";
        case ACTION_RELOAD_WIELDED:
            return "reload_wielded";
        case ACTION_UNLOAD:
            return "unload";
        case ACTION_MEND:
            return "mend";
        case ACTION_THROW:
            return "throw";
        case ACTION_FIRE:
            return "fire";
        case ACTION_FIRE_BURST:
            return "fire_burst";
        case ACTION_CAST_SPELL:
            return "cast_spell";
        case ACTION_SELECT_FIRE_MODE:
            return "select_fire_mode";
        case ACTION_DROP:
            return "drop";
        case ACTION_DIR_DROP:
            return "drop_adj";
        case ACTION_BIONICS:
            return "bionics";
        case ACTION_MUTATIONS:
            return "mutations";
        case ACTION_SORT_ARMOR:
            return "sort_armor";
        case ACTION_WAIT:
            return "wait";
        case ACTION_CRAFT:
            return "craft";
        case ACTION_RECRAFT:
            return "recraft";
        case ACTION_LONGCRAFT:
            return "long_craft";
        case ACTION_CONSTRUCT:
            return "construct";
        case ACTION_DISASSEMBLE:
            return "disassemble";
        case ACTION_SLEEP:
            return "sleep";
        case ACTION_CONTROL_VEHICLE:
            return "control_vehicle";
        case ACTION_TOGGLE_AUTO_TRAVEL_MODE:
            return "auto_travel_mode";
        case ACTION_TOGGLE_SAFEMODE:
            return "safemode";
        case ACTION_TOGGLE_AUTOSAFE:
            return "autosafe";
        case ACTION_TOGGLE_THIEF_MODE:
            return "toggle_thief_mode";
        case ACTION_IGNORE_ENEMY:
            return "ignore_enemy";
        case ACTION_WHITELIST_ENEMY:
            return "whitelist_enemy";
        case ACTION_SAVE:
            return "save";
        case ACTION_QUICKSAVE:
            return "quicksave";
        case ACTION_QUICKLOAD:
            return "quickload";
        case ACTION_QUIT:
            return "quit";
        case ACTION_PL_INFO:
            return "player_data";
        case ACTION_MAP:
            return "map";
        case ACTION_SKY:
            return "sky";
        case ACTION_MISSIONS:
            return "missions";
        case ACTION_FACTIONS:
            return "factions";
        case ACTION_SCORES:
            return "scores";
        case ACTION_MORALE:
            return "morale";
        case ACTION_MESSAGES:
            return "messages";
        case ACTION_HELP:
            return "help";
        case ACTION_DEBUG:
            return "debug";
        case ACTION_DISPLAY_SCENT:
            return "debug_scent";
        case ACTION_DISPLAY_SCENT_TYPE:
            return "debug_scent_type";
        case ACTION_DISPLAY_TEMPERATURE:
            return "debug_temp";
        case ACTION_DISPLAY_VEHICLE_AI:
            return "debug_vehicle_ai";
        case ACTION_DISPLAY_VISIBILITY:
            return "debug_visibility";
        case ACTION_DISPLAY_LIGHTING:
            return "debug_lighting";
        case ACTION_DISPLAY_RADIATION:
            return "debug_radiation";
        case ACTION_TOGGLE_DEBUG_MODE:
            return "debug_mode";
        case ACTION_ZOOM_OUT:
            return "zoom_out";
        case ACTION_ZOOM_IN:
            return "zoom_in";
        case ACTION_TOGGLE_FULLSCREEN:
            return "toggle_fullscreen";
        case ACTION_TOGGLE_PIXEL_MINIMAP:
            return "toggle_pixel_minimap";
        case ACTION_TOGGLE_PANEL_ADM:
            return "toggle_panel_adm";
        case ACTION_PANEL_MGMT:
            return "panel_mgmt";
        case ACTION_RELOAD_TILESET:
            return "reload_tileset";
        case ACTION_TOGGLE_AUTO_FEATURES:
            return "toggle_auto_features";
        case ACTION_TOGGLE_AUTO_PULP_BUTCHER:
            return "toggle_auto_pulp_butcher";
        case ACTION_TOGGLE_AUTO_MINING:
            return "toggle_auto_mining";
        case ACTION_TOGGLE_AUTO_FORAGING:
            return "toggle_auto_foraging";
        case ACTION_TOGGLE_AUTO_PICKUP:
            return "toggle_auto_pickup";
        case ACTION_ACTIONMENU:
            return "action_menu";
        case ACTION_ITEMACTION:
            return "item_action_menu";
        case ACTION_SELECT:
            return "SELECT";
        case ACTION_SEC_SELECT:
            return "SEC_SELECT";
        case ACTION_AUTOATTACK:
            return "autoattack";
        case ACTION_MAIN_MENU:
            return "main_menu";
        case ACTION_KEYBINDINGS:
            return "open_keybindings";
        case ACTION_OPTIONS:
            return "open_options";
        case ACTION_AUTOPICKUP:
            return "open_autopickup";
        case ACTION_AUTONOTES:
            return "open_autonotes";
        case ACTION_SAFEMODE:
            return "open_safemode";
        case ACTION_COLOR:
            return "open_color";
        case ACTION_WORLD_MODS:
            return "open_world_mods";
        case ACTION_NULL:
            return "null";
        default:
            return "unknown";
    }
}

```


## base: 8b3c124:game.cpp

commit 8b3c124e7cb887e71b0db7b46c0bd873603f39db (2024-09-16): remove ACT_VIEW_RECIPE: just open the menu
file: src/game.cpp

### The change
```
diff --git a/src/game.cpp b/src/game.cpp
index df681b8e2b..a36afbeec7 100644
--- a/src/game.cpp
+++ b/src/game.cpp
@@ -207,61 +207,60 @@
 #include "visitable.h"
 #include "vpart_position.h"
 #include "vpart_range.h"
 #include "wcwidth.h"
 #include "weakpoint.h"
 #include "weather.h"
 #include "weather_type.h"
 #include "worldfactory.h"
 
 #if defined(TILES)
 #include "sdl_utils.h"
 #endif // TILES
 
 #if defined(__clang__) || defined(__GNUC__)
 #define UNUSED __attribute__((unused))
 #else
 #define UNUSED
 #endif
 
 static const activity_id ACT_BLEED( "ACT_BLEED" );
 static const activity_id ACT_BUTCHER( "ACT_BUTCHER" );
 static const activity_id ACT_BUTCHER_FULL( "ACT_BUTCHER_FULL" );
 static const activity_id ACT_DISMEMBER( "ACT_DISMEMBER" );
 static const activity_id ACT_DISSECT( "ACT_DISSECT" );
 static const activity_id ACT_FIELD_DRESS( "ACT_FIELD_DRESS" );
 static const activity_id ACT_QUARTER( "ACT_QUARTER" );
 static const activity_id ACT_SKIN( "ACT_SKIN" );
 static const activity_id ACT_TRAIN( "ACT_TRAIN" );
 static const activity_id ACT_TRAIN_TEACHER( "ACT_TRAIN_TEACHER" );
 static const activity_id ACT_TRAVELLING( "ACT_TRAVELLING" );
-static const activity_id ACT_VIEW_RECIPE( "ACT_VIEW_RECIPE" );
 
 static const ascii_art_id ascii_art_ascii_tombstone( "ascii_tombstone" );
 
 static const bionic_id bio_jointservo( "bio_jointservo" );
 static const bionic_id bio_probability_travel( "bio_probability_travel" );
 static const bionic_id bio_remote( "bio_remote" );
 
 static const character_modifier_id character_modifier_slip_prevent_mod( "slip_prevent_mod" );
 
 static const climbing_aid_id climbing_aid_ability_WALL_CLING( "ability_WALL_CLING" );
 static const climbing_aid_id climbing_aid_default( "default" );
 static const climbing_aid_id climbing_aid_furn_CLIMBABLE( "furn_CLIMBABLE" );
 
 static const damage_type_id damage_acid( "acid" );
 static const damage_type_id damage_bash( "bash" );
 static const damage_type_id damage_cut( "cut" );
 
 static const efftype_id effect_adrenaline_mycus( "adrenaline_mycus" );
 static const efftype_id effect_asked_to_train( "asked_to_train" );
 static const efftype_id effect_blind( "blind" );
 static const efftype_id effect_bouldering( "bouldering" );
 static const efftype_id effect_contacts( "contacts" );
 static const efftype_id effect_cramped_space( "cramped_space" );
 static const efftype_id effect_docile( "docile" );
 static const efftype_id effect_downed( "downed" );
 static const efftype_id effect_fake_common_cold( "fake_common_cold" );
 static const efftype_id effect_fake_flu( "fake_flu" );
 static const efftype_id effect_gliding( "gliding" );
 static const efftype_id effect_laserlocked( "laserlocked" );
 static const efftype_id effect_led_by_leash( "led_by_leash" );
@@ -1865,60 +1864,101 @@ static hint_rating rate_action_view_recipe( avatar &you, const item &it )
         const recipe &craft_recipe = it.get_making();
         if( craft_recipe.is_null() || !craft_recipe.ident().is_valid() ) {
             return hint_rating::cant;
         } else if( you.get_group_available_recipes().contains( &craft_recipe ) ) {
             return hint_rating::good;
         }
     } else {
         itype_id item = it.typeId();
         bool is_byproduct = false;  // product or byproduct
         bool can_craft = false;
         // Does a recipe for the item exist?
         for( const auto& [_, r] : recipe_dict ) {
             if( !r.obsolete && ( item == r.result() || r.in_byproducts( item ) ) ) {
                 is_byproduct = true;
                 // If a recipe exists, does my group know it?
                 if( you.get_group_available_recipes().contains( &r ) ) {
                     can_craft = true;
                     break;
                 }
             }
         }
         if( !is_byproduct ) {
             return hint_rating::cant;
         } else if( can_craft ) {
             return hint_rating::good;
         }
     }
     return hint_rating::iffy;
 }
 
+static void view_recipe_crafting_menu( const item &it )
+{
+    avatar &you = get_avatar();
+    std::string itname;
+    if( it.is_craft() ) {
+        recipe_id id = it.get_making().ident();
+        if( !you.get_group_available_recipes().contains( &id.obj() ) ) {
+            add_msg( m_info, _( "You don't know how to craft the %s!" ), id->result_name() );
+            return;
+        }
+        you.craft( std::nullopt, id );
+        return;
+    }
+    itype_id item = it.typeId();
+    itname = item->nname( 1U );
+
+    bool is_byproduct = false;  // product or byproduct
+    bool can_craft = false;
+    // Does a recipe for the item exist?
+    for( const auto& [_, r] : recipe_dict ) {
+        if( !r.obsolete && ( item == r.result() || r.in_byproducts( item ) ) ) {
+            is_byproduct = true;
+            // If a recipe exists, does my group know it?
+            if( you.get_group_available_recipes().contains( &r ) ) {
+                can_craft = true;
+                break;
+            }
+        }
+    }
+    if( !is_byproduct ) {
+        add_msg( m_info, _( "You wonder if it's even possible to craft the %s…" ), itname );
+        return;
+    } else if( !can_craft ) {
+        add_msg( m_info, _( "You don't know how to craft the %s!" ), itname );
+        return;
+    }
+
+    std::string filterstring = string_format( "r:%s", itname );
+    you.craft( std::nullopt, recipe_id(), filterstring );
+}
+
 static hint_rating rate_action_eat( const avatar &you, const item &it )
 {
     if( it.is_container() ) {
         hint_rating best_rate = hint_rating::cant;
         it.visit_items( [&you, &best_rate]( item * node, item * ) {
             if( you.can_consume_as_is( *node ) )  {
                 ret_val<edible_rating> rate = you.will_eat( *node );
                 if( rate.success() ) {
                     best_rate = hint_rating::good;
                     return VisitResponse::ABORT;
                 } else if( rate.value() != INEDIBLE || rate.value() != INEDIBLE_MUTATION ) {
                     best_rate = hint_rating::iffy;
                 }
             }
             return VisitResponse::NEXT;
         } );
         return best_rate;
     }
 
     if( !you.can_consume_as_is( it ) ) {
         return hint_rating::cant;
     }
 
     const auto rating = you.will_eat( it );
     if( rating.success() ) {
         return hint_rating::good;
     } else if( rating.value() == INEDIBLE || rating.value() == INEDIBLE_MUTATION ) {
         return hint_rating::cant;
     }
 
@@ -2282,68 +2322,61 @@ int game::inventory_item_menu( item_location locThisItem,
                 case 'p':
                     reload( locThisItem, true );
                     break;
                 case 'm':
                     avatar_action::mend( u, locThisItem );
                     break;
                 case 'R':
                     u.read( locThisItem );
                     break;
                 case 'D':
                     u.disassemble( locThisItem, false );
                     break;
                 case 'f':
                     oThisItem.is_favorite = !oThisItem.is_favorite;
                     if( locThisItem.has_parent() ) {
                         item_location parent = locThisItem.parent_item();
                         item_pocket *const pocket = locThisItem.parent_pocket();
                         if( pocket ) {
                             pocket->restack();
                         } else {
                             debugmsg( "parent container does not contain item" );
                         }
                     }
                     break;
                 case 'v':
                     if( oThisItem.is_container() ) {
                         oThisItem.favorite_settings_menu();
                     }
                     break;
                 case 'V': {
-                    int is_recipe = 0;
-                    std::string this_itype = oThisItem.typeId().str();
-                    if( oThisItem.is_craft() ) {
-                        this_itype = oThisItem.get_making().ident().str();
-                        is_recipe = 1;
-                    }
-                    player_activity recipe_act = player_activity( ACT_VIEW_RECIPE, 0, is_recipe, 0, this_itype );
-                    u.assign_activity( recipe_act );
+                    view_recipe_crafting_menu( oThisItem );
                     break;
                 }
                 case 'i':
                     if( oThisItem.is_container() ) {
                         game_menus::inv::insert_items( u, locThisItem );
                     }
                     break;
                 case 'o':
                     if( oThisItem.is_container() && oThisItem.num_item_stacks() > 0 ) {
                         game_menus::inv::common( locThisItem, u );
                     }
                     break;
                 case '=':
                     game_menus::inv::reassign_letter( u, oThisItem );
                     break;
                 case KEY_PPAGE:
                     iScrollPos -= iScrollHeight;
                     if( ui ) {
                         ui->invalidate_ui();
                     }
                     break;
                 case KEY_NPAGE:
                     iScrollPos += iScrollHeight;
                     if( ui ) {
                         ui->invalidate_ui();
                     }
                     break;
                 case '+':
                     if( !bHPR ) {
                         get_auto_pickup().add_rule( &oThisItem, true );

```


## base: 48439d4:item_location.cpp

commit 48439d42864dc8fca7c58b08da4e230d088d0ff6 (2021-01-27): Move recursive contain check to a member function of item_location
file: src/item_location.cpp

### The change
```
diff --git a/src/item_location.cpp b/src/item_location.cpp
index dcc3509e21..2c52699707 100644
--- a/src/item_location.cpp
+++ b/src/item_location.cpp
@@ -798,60 +798,70 @@ bool item_location::parents_can_contain_recursive( item *it ) const
 {
     if( !has_parent() ) {
         return true;
     }
 
     item_location parent = parent_item();
     item_pocket *pocket = parent->contents.contained_where( *get_item() );
 
     if( pocket->can_contain( *it ).success() ) {
         return parent.parents_can_contain_recursive( it );
     }
 
     return false;
 }
 
 int item_location::max_charges_by_parent_recursive( const item &it ) const
 {
     if( !has_parent() ) {
         return item::INFINITE_CHARGES;
     }
 
     item_location parent = parent_item();
     item_pocket *pocket = parent->contents.contained_where( *get_item() );
 
     return std::min( { it.charges_per_volume( pocket->remaining_volume() ),
                        it.charges_per_weight( pocket->remaining_weight() ),
                        pocket->rigid() ? item::INFINITE_CHARGES : parent.max_charges_by_parent_recursive( it )
                      } );
 }
 
+bool item_location::eventually_contains( item_location loc ) const
+{
+    while( loc.has_parent() ) {
+        if( ( loc = loc.parent_item() ) == *this ) {
+            return true;
+        }
+    }
+    return false;
+}
+
 item_location::type item_location::where() const
 {
     return ptr->where();
 }
 
 tripoint item_location::position() const
 {
     return ptr->position();
 }
 
 std::string item_location::describe( const Character *ch ) const
 {
     return ptr->describe( ch );
 }
 
 item_location item_location::obtain( Character &ch, int qty )
 {
     if( !ptr->valid() ) {
         debugmsg( "item location does not point to valid item" );
         return item_location();
     }
     return ptr->obtain( ch, qty );
 }
 
 int item_location::obtain_cost( const Character &ch, int qty ) const
 {
     return ptr->obtain_cost( ch, qty );
 }
 
 void item_location::remove_item()

```


## base: 25abfe3:npc.cpp

commit 25abfe3b4b4b6249c6d03925ce21d738fe37cefc (2019-04-29): NPCs: advance effect durations during on_load()
file: src/npc.cpp

### The change
```
diff --git a/src/npc.cpp b/src/npc.cpp
index 77b21a8ac6..50726ff9f1 100644
--- a/src/npc.cpp
+++ b/src/npc.cpp
@@ -1,43 +1,44 @@
 #include "npc.h"
 
 #include <limits.h>
 #include <math.h>
 #include <stdlib.h>
 #include <algorithm>
 #include <functional>
 #include <limits>
 #include <sstream>
 
 #include "ammo.h"
 #include "auto_pickup.h"
 #include "coordinate_conversions.h"
+#include "effect.h"
 #include "game.h"
 #include "item_group.h"
 #include "itype.h"
 #include "iuse_actor.h"
 #include "json.h"
 #include "map.h"
 #include "mapdata.h"
 #include "map_iterator.h"
 #include "messages.h"
 #include "mission.h"
 #include "morale_types.h"
 #include "mutation.h"
 #include "npc_class.h"
 #include "output.h"
 #include "overmap.h"
 #include "overmapbuffer.h"
 #include "skill.h"
 #include "sounds.h"
 #include "string_formatter.h"
 #include "trait_group.h"
 #include "veh_type.h"
 #include "vehicle.h"
 #include "vpart_position.h"
 #include "vpart_reference.h" // IWYU pragma: keep
 #include "bodypart.h"
 #include "cata_utility.h"
 #include "character.h"
 #include "damage.h"
 #include "debug.h"
 #include "faction.h"
@@ -2031,75 +2032,93 @@ void npc::add_msg_player_or_npc( const game_message_type type, const std::string
 {
     if( g->u.sees( *this ) ) {
         add_msg( type, replace_with_npc_name( npc_msg ) );
     }
 }
 
 void npc::add_msg_player_or_say( const std::string &/*player_msg*/,
                                  const std::string &npc_speech ) const
 {
     say( npc_speech );
 }
 
 void npc::add_msg_player_or_say( const game_message_type /*type*/,
                                  const std::string &/*player_msg*/, const std::string &npc_speech ) const
 {
     say( npc_speech );
 }
 
 void npc::add_new_mission( class mission *miss )
 {
     chatbin.add_new_mission( miss );
 }
 
 void npc::on_unload()
 {
     last_updated = calendar::turn;
 }
 
 void npc::on_load()
 {
+    const auto advance_effects = [&]( const time_duration & elapsed_dur ) {
+        for( auto &elem : *effects ) {
+            for( auto &_effect_it : elem.second ) {
+                effect &e = _effect_it.second;
+                const time_duration &time_left = e.get_duration();
+                if( time_left > 1_turns ) {
+                    if( time_left < elapsed_dur ) {
+                        e.set_duration( 1_turns );
+                    } else {
+                        e.set_duration( time_left - elapsed_dur );
+                    }
+                }
+            }
+        }
+    };
     // Cap at some reasonable number, say 2 days
     const time_duration dt = std::min( calendar::turn - last_updated, 2_days );
     // TODO: Sleeping, healing etc.
     last_updated = calendar::turn;
     time_point cur = calendar::turn - dt;
     add_msg( m_debug, "on_load() by %s, %d turns", name, to_turns<int>( dt ) );
     // First update with 30 minute granularity, then 5 minutes, then turns
     for( ; cur < calendar::turn - 30_minutes; cur += 30_minutes + 1_turns ) {
         update_body( cur, cur + 30_minutes );
+        advance_effects( 30_minutes );
     }
     for( ; cur < calendar::turn - 5_minutes; cur += 5_minutes + 1_turns ) {
         update_body( cur, cur + 5_minutes );
+        advance_effects( 5_minutes );
     }
     for( ; cur < calendar::turn; cur += 1_turns ) {
         update_body( cur, cur + 1_turns );
+        process_effects();
     }
 
     if( dt > 0_turns ) {
         // This ensures food is properly rotten at load
         // Otherwise NPCs try to eat rotten food and fail
         process_active_items();
         // give NPCs that are doing activities a pile of moves
         if( has_destination() || activity ) {
             mod_moves( to_moves<int>( dt ) );
         }
     }
 
     // Not necessarily true, but it's not a bad idea to set this
     has_new_items = true;
 
     // for spawned npcs
     if( g->m.has_flag( "UNSTABLE", pos() ) ) {
         add_effect( effect_bouldering, 1_turns, num_bp, true );
     } else if( has_effect( effect_bouldering ) ) {
         remove_effect( effect_bouldering );
     }
     if( g->m.veh_at( pos() ).part_with_feature( VPFLAG_BOARDABLE, true ) && !in_vehicle ) {
         g->m.board_vehicle( pos(), this );
     }
 }
 
 void npc_chatbin::add_new_mission( mission *miss )
 {
     if( miss == nullptr ) {
         return;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return _( "Unknown attitude" );
}

void npc::setID( int i )
{
    this->player::setID( i );
}

//message related stuff

//message related stuff
void npc::add_msg_if_npc( const std::string &msg ) const
{
    add_msg( replace_with_npc_name( msg ) );
}

void npc::add_msg_player_or_npc( const std::string &/*player_msg*/,
                                 const std::string &npc_msg ) const
{
    if( g->u.sees( *this ) ) {
        add_msg( replace_with_npc_name( npc_msg ) );
    }

```


## base: b0670a3:iuse.cpp

commit b0670a39d2d3d71e2efc1d79b43e0c7ded0c033b (2012-10-17): Added picket fences to crowbar iuse.
file: iuse.cpp

### The change
```
diff --git a/iuse.cpp b/iuse.cpp
index 79d20c5b63..dee769ce92 100644
--- a/iuse.cpp
+++ b/iuse.cpp
@@ -1104,60 +1104,71 @@ void iuse::crowbar(game *g, player *p, item *it, bool t)
    p->moves -= (500 - (p->str_cur * 5));
    g->m.ter(dirx, diry) = t_manhole;
    g->m.add_item(p->posx, p->posy, g->itypes[itm_manhole_cover], 0);
   } else {
    g->add_msg_if_player(p,"You pry, but cannot lift the manhole cover.");
    p->moves -= 100;
   }
  } else if (g->m.ter(dirx, diry) == t_crate_c) {
   if (p->str_cur >= rng(3, 30)) {
    g->add_msg_if_player(p,"You pop the crate open.");
    p->moves -= (150 - (p->str_cur * 5));
    g->m.ter(dirx, diry) = t_crate_o;
   } else {
    g->add_msg_if_player(p,"You pry, but cannot open the crate.");
    p->moves -= 100;
   } 
  } else {
   int nails = 0, boards = 0;
   ter_id newter;
   switch (g->m.ter(dirx, diry)) {
   case t_window_boarded:
    nails =  8;
    boards = 3;
    newter = t_window_empty;
    break;
   case t_door_boarded:
    nails = 12;
    boards = 3;
    newter = t_door_b;
    break;
+  case t_picket_fence_h:
+   nails = 6;
+   boards = 3;
+   newter = t_fence_post;
+   break;
+  case t_picket_fence_v:
+   nails = 6;
+   boards = 3;
+   newter = t_fence_post;
+   break;
+
   default:
    g->add_msg_if_player(p,"There's nothing to pry there.");
    return;
   }
   p->moves -= 500;
   item it_nails(g->itypes[itm_nail], 0, g->nextinv);
   it_nails.charges = nails;
   g->m.add_item(p->posx, p->posy, it_nails);
   item board(g->itypes[itm_2x4], 0, g->nextinv);
   for (int i = 0; i < boards; i++)
    g->m.add_item(p->posx, p->posy, board);
   g->m.ter(dirx, diry) = newter;
  }
 }
 
 void iuse::makemound(game *g, player *p, item *it, bool t)
 {
  if (g->m.has_flag(diggable, p->posx, p->posy)) {
   g->add_msg_if_player(p,"You churn up the earth here.");
   p->moves = -300;
   g->m.ter(p->posx, p->posy) = t_dirtmound;
  } else
   g->add_msg_if_player(p,"You can't churn up this ground.");
 }
 
 void iuse::dig(game *g, player *p, item *it, bool t)
 {
  g->add_msg_if_player(p,"You can dig a pit via the construction menu--hit *");
 /*
  int dirx, diry;

```


## base: 31f9146:output.cpp

commit 31f9146cebce0518e331f89c374e895573638d38 (2018-01-26): Add non-template implementation of wprintz in the cpp file.
file: src/output.cpp

### The change
```
diff --git a/src/output.cpp b/src/output.cpp
index 05f1b7aeef..f5873ef49b 100644
--- a/src/output.cpp
+++ b/src/output.cpp
@@ -2098,30 +2098,37 @@ int get_terminal_width()
 int get_terminal_height()
 {
     return get_option<int>( "TERMINAL_Y" );
 }
 
 bool is_draw_tiles_mode()
 {
     return false;
 }
 
 void play_music( std::string )
 {
 }
 
 void update_music_volume()
 {
 }
 
 void refresh_display()
 {
 }
 #endif
 
 void mvwprintz( const catacurses::window &w, const int y, const int x, const nc_color &FG,
                 const std::string &text )
 {
     wattron( w, FG );
     mvwprintw( w, y, x, text );
     wattroff( w, FG );
 }
+
+void wprintz( const catacurses::window &w, const nc_color &FG, const std::string &text )
+{
+    wattron( w, FG );
+    wprintw( w, text );
+    wattroff( w, FG );
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void mvwprintz( const catacurses::window &w, const int y, const int x, const nc_color &FG,
                const std::string &text )
{
    wattron( w, FG );
    mvwprintw( w, y, x, text );
    wattroff( w, FG );
}

void wprintz( const catacurses::window &w, const nc_color &FG, const std::string &text )
{
    wattron( w, FG );
    wprintw( w, text );
    wattroff( w, FG );
}

```


## base: 6ba7252:harvest.cpp

commit 6ba7252bb8bcaa15224737efb0836222a268b3a7 (2024-08-30): add and use reader for harvest_entry
file: src/harvest.cpp

### The change
```
diff --git a/src/harvest.cpp b/src/harvest.cpp
index 4d9559a0e8..7125939922 100644
--- a/src/harvest.cpp
+++ b/src/harvest.cpp
@@ -126,153 +126,177 @@ void harvest_drop_type::load( const JsonObject &jo, const std::string_view )
     } else if( jo.has_member( "harvest_skills" ) ) {
         optional( jo, was_loaded, "harvest_skills", harvest_skills );
     } else {
         harvest_skills.emplace_back( skill_survival );
     }
 }
 
 const std::vector<harvest_drop_type> &harvest_drop_type::get_all()
 {
     return harvest_drop_type_factory.get_all();
 }
 
 void harvest_entry::load( const JsonObject &jo )
 {
     mandatory( jo, was_loaded, "drop", drop );
 
     optional( jo, was_loaded, "type", type, harvest_drop_type_id::NULL_ID() );
     optional( jo, was_loaded, "base_num", base_num, { 1.0f, 1.0f } );
     optional( jo, was_loaded, "scale_num", scale_num, { 0.0f, 0.0f } );
     optional( jo, was_loaded, "max", max, 1000 );
     optional( jo, was_loaded, "mass_ratio", mass_ratio, 0.00f );
     optional( jo, was_loaded, "flags", flags );
     optional( jo, was_loaded, "faults", faults );
 }
 
 void harvest_entry::deserialize( const JsonObject &jo )
 {
     load( jo );
 }
 
+bool harvest_entry::operator==( const harvest_entry &rhs ) const
+{
+    return drop == rhs.drop;
+}
+
+class harvest_entry_reader : public generic_typed_reader<harvest_entry_reader>
+{
+    public:
+        harvest_entry get_next( const JsonValue &jv ) const {
+            JsonObject jo = jv.get_object();
+            harvest_entry ret;
+            mandatory( jo, false, "drop", ret.drop );
+
+            optional( jo, false, "type", ret.type, harvest_drop_type_id::NULL_ID() );
+            optional( jo, false, "base_num", ret.base_num, { 1.0f, 1.0f } );
+            optional( jo, false, "scale_num", ret.scale_num, { 0.0f, 0.0f } );
+            optional( jo, false, "max", ret.max, 1000 );
+            optional( jo, false, "mass_ratio", ret.mass_ratio, 0.00f );
+            optional( jo, false, "flags", ret.flags );
+            optional( jo, false, "faults", ret.faults );
+            return ret;
+        }
+};
+
 void harvest_list::finalize()
 {
     std::transform( entries_.begin(), entries_.end(), std::inserter( names_, names_.begin() ),
     []( const harvest_entry & entry ) {
         return item::type_is_defined( itype_id( entry.drop ) ) ?
                item::nname( itype_id( entry.drop ) ) : "";
     } );
 }
 
 void harvest_list::finalize_all()
 {
     for( const harvest_list &pr : get_all() ) {
         const_cast<harvest_list &>( pr ).finalize();
     }
 }
 
 void harvest_list::load( const JsonObject &obj, const std::string_view )
 {
     mandatory( obj, was_loaded, "id", id );
-    mandatory( obj, was_loaded, "entries", entries_ );
+    mandatory( obj, was_loaded, "entries", entries_, harvest_entry_reader{} );
 
     optional( obj, was_loaded, "butchery_requirements", butchery_requirements_,
               butchery_requirements_default );
     optional( obj, was_loaded, "message", message_ );
     optional( obj, was_loaded, "leftovers", leftovers, itype_ruined_chunks );
 }
 
 void harvest_list::load_harvest_list( const JsonObject &jo, const std::string &src )
 {
     harvest_list_factory.load( jo, src );
 }
 
 const std::vector<harvest_list> &harvest_list::get_all()
 {
     return harvest_list_factory.get_all();
 }
 
 void harvest_list::check_consistency()
 {
     for( const harvest_list &hl : get_all() ) {
         const std::string hl_id = hl.id.c_str();
         auto error_func = [&]( const harvest_entry & entry ) {
             std::string errorlist;
             if( entry.type.is_null() ) {
                 // Type id is null
                 if( item::type_is_defined( itype_id( entry.drop ) ) ) {
                     return errorlist;
                 }
                 errorlist += "null type";
             } else if( !entry.type.is_valid() ) {
                 // Type id is invalid
                 errorlist += "invalid type \"" + entry.type.str() + "\"";
             } else if( ( entry.type->is_item_group() &&
                          !item_group::group_is_defined( item_group_id( entry.drop ) ) ) ||
                        ( !entry.type->is_item_group() && !item::type_is_defined( itype_id( entry.drop ) ) ) ) {
                 // Specified as item_group but no such group exists, or
                 // specified as single itype but no such itype exists
                 errorlist += entry.drop;
             }
             return errorlist;
         };
         const std::string errors = enumerate_as_string( hl.entries_.begin(), hl.entries_.end(),
                                    error_func );
         if( !errors.empty() ) {
             debugmsg( "Harvest list %s has invalid entry: %s", hl_id, errors );
         }
         if( !hl.leftovers.is_valid() ) {
             debugmsg( "Harvest id %s has invalid leftovers: %s", hl.id.c_str(), hl.leftovers.c_str() );
         }
     }
 }
 
 void harvest_list::reset()
 {
     harvest_list_factory.reset();
 }
 
-std::list<harvest_entry>::const_iterator harvest_list::begin() const
+std::vector<harvest_entry>::const_iterator harvest_list::begin() const
 {
     return entries().begin();
 }
 
-std::list<harvest_entry>::const_iterator harvest_list::end() const
+std::vector<harvest_entry>::const_iterator harvest_list::end() const
 {
     return entries().end();
 }
 
-std::list<harvest_entry>::const_reverse_iterator harvest_list::rbegin() const
+std::vector<harvest_entry>::const_reverse_iterator harvest_list::rbegin() const
 {
     return entries().rbegin();
 }
 
-std::list<harvest_entry>::const_reverse_iterator harvest_list::rend() const
+std::vector<harvest_entry>::const_reverse_iterator harvest_list::rend() const
 {
     return entries().rend();
 }
 
 std::string harvest_list::describe( int at_skill ) const
 {
     if( empty() ) {
         return "";
     }
 
     return enumerate_as_string( entries().begin(), entries().end(),
     [at_skill]( const harvest_entry & en ) {
         float min_f = en.base_num.first;
         float max_f = en.base_num.second;
         if( at_skill >= 0 ) {
             min_f += en.scale_num.first * at_skill;
             max_f += en.scale_num.second * at_skill;
         } else {
             max_f = en.max;
         }
         // TODO: Avoid repetition here by making a common harvest drop function
         int max_drops = std::min<int>( en.max, std::round( std::max( 0.0f, max_f ) ) );
         int min_drops = std::max<int>( 0.0f, std::round( std::min( min_f, max_f ) ) );
         if( max_drops <= 0 ) {
             return std::string();
         }
 
         std::string ss;
         ss += "<bold>" + item::nname( itype_id( en.drop ), max_drops ) + "</bold>";
         // If the number is unspecified, just list the type


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        harvest_entry get_next( const JsonValue &jv ) const {
            JsonObject jo = jv.get_object();
            harvest_entry ret;
            mandatory( jo, false, "drop", ret.drop );

            optional( jo, false, "type", ret.type, harvest_drop_type_id::NULL_ID() );
            optional( jo, false, "base_num", ret.base_num, { 1.0f, 1.0f } );
            optional( jo, false, "scale_num", ret.scale_num, { 0.0f, 0.0f } );
            optional( jo, false, "max", ret.max, 1000 );
            optional( jo, false, "mass_ratio", ret.mass_ratio, 0.00f );
            optional( jo, false, "flags", ret.flags );
            optional( jo, false, "faults", ret.faults );
            return ret;
        }

    return entries().begin();
}

std::vector<harvest_entry>::const_iterator harvest_list::end() const
{
    return entries().end();
}

std::vector<harvest_entry>::const_reverse_iterator harvest_list::rbegin() const
{
    return entries().rbegin();
}

std::vector<harvest_entry>::const_reverse_iterator harvest_list::rend() const
{
    return entries().rend();
}

std::string harvest_list::describe( int at_skill ) const
{
    if( empty() ) {
        return "";
    }

    return entries().end();
}

std::vector<harvest_entry>::const_reverse_iterator harvest_list::rbegin() const
{
    return entries().rbegin();
}

std::vector<harvest_entry>::const_reverse_iterator harvest_list::rend() const
{
    return entries().rend();
}

std::string harvest_list::describe( int at_skill ) const
{
    if( empty() ) {
        return "";
    }

    return entries().rbegin();
}

std::vector<harvest_entry>::const_reverse_iterator harvest_list::rend() const
{
    return entries().rend();
}

std::string harvest_list::describe( int at_skill ) const
{
    if( empty() ) {
        return "";
    }

```


## base: 6abaaad:input.cpp

commit 6abaaad18931cb13d711c536c12a94483e7cfbc8 (2020-07-02): Support keypad keys
file: src/input.cpp

### The change
```
diff --git a/src/input.cpp b/src/input.cpp
index e748ff1eaf..f789caf23a 100644
--- a/src/input.cpp
+++ b/src/input.cpp
@@ -474,60 +474,76 @@ void input_manager::init_keycode_mapping()
         // it gets properly translated.
         add_keyboard_char_keycode_pair( KEY_F( i ), string_format( "F%d", i ) );
     }
 
     static const std::vector<std::pair<int, std::string>> keyboard_code_keycode_pair = {
         { keycode::backspace, translate_marker_context( "key name", "BACKSPACE" ) },
         { keycode::tab,       translate_marker_context( "key name", "TAB" ) },
         { keycode::return_,   translate_marker_context( "key name", "RETURN" ) },
         { keycode::escape,    translate_marker_context( "key name", "ESC" ) },
         { keycode::space,     translate_marker_context( "key name", "SPACE" ) },
         { keycode::f1,        translate_marker_context( "key name", "F1" ) },
         { keycode::f2,        translate_marker_context( "key name", "F2" ) },
         { keycode::f3,        translate_marker_context( "key name", "F3" ) },
         { keycode::f4,        translate_marker_context( "key name", "F4" ) },
         { keycode::f5,        translate_marker_context( "key name", "F5" ) },
         { keycode::f6,        translate_marker_context( "key name", "F6" ) },
         { keycode::f7,        translate_marker_context( "key name", "F7" ) },
         { keycode::f8,        translate_marker_context( "key name", "F8" ) },
         { keycode::f9,        translate_marker_context( "key name", "F9" ) },
         { keycode::f10,       translate_marker_context( "key name", "F10" ) },
         { keycode::f11,       translate_marker_context( "key name", "F11" ) },
         { keycode::f12,       translate_marker_context( "key name", "F12" ) },
         { keycode::ppage,     translate_marker_context( "key name", "PPAGE" ) },
         { keycode::home,      translate_marker_context( "key name", "HOME" ) },
         { keycode::end,       translate_marker_context( "key name", "END" ) },
         { keycode::npage,     translate_marker_context( "key name", "NPAGE" ) },
         { keycode::right,     translate_marker_context( "key name", "RIGHT" ) },
         { keycode::left,      translate_marker_context( "key name", "LEFT" ) },
         { keycode::down,      translate_marker_context( "key name", "DOWN" ) },
         { keycode::up,        translate_marker_context( "key name", "UP" ) },
+        { keycode::kp_divide, translate_marker_context( "key name", "KEYPAD_DIVIDE" ) },
+        { keycode::kp_multiply, translate_marker_context( "key name", "KEYPAD_MULTIPLY" ) },
+        { keycode::kp_minus,  translate_marker_context( "key name", "KEYPAD_MINUS" ) },
+        { keycode::kp_plus,   translate_marker_context( "key name", "KEYPAD_PLUS" ) },
+        { keycode::kp_enter,  translate_marker_context( "key name", "KEYPAD_ENTER" ) },
+        { keycode::kp_1,      translate_marker_context( "key name", "KEYPAD_1" ) },
+        { keycode::kp_2,      translate_marker_context( "key name", "KEYPAD_2" ) },
+        { keycode::kp_3,      translate_marker_context( "key name", "KEYPAD_3" ) },
+        { keycode::kp_4,      translate_marker_context( "key name", "KEYPAD_4" ) },
+        { keycode::kp_5,      translate_marker_context( "key name", "KEYPAD_5" ) },
+        { keycode::kp_6,      translate_marker_context( "key name", "KEYPAD_6" ) },
+        { keycode::kp_7,      translate_marker_context( "key name", "KEYPAD_7" ) },
+        { keycode::kp_8,      translate_marker_context( "key name", "KEYPAD_8" ) },
+        { keycode::kp_9,      translate_marker_context( "key name", "KEYPAD_9" ) },
+        { keycode::kp_0,      translate_marker_context( "key name", "KEYPAD_0" ) },
+        { keycode::kp_period, translate_marker_context( "key name", "KEYPAD_PERIOD" ) },
         { keycode::f13,       translate_marker_context( "key name", "F13" ) },
         { keycode::f14,       translate_marker_context( "key name", "F14" ) },
         { keycode::f15,       translate_marker_context( "key name", "F15" ) },
         { keycode::f16,       translate_marker_context( "key name", "F16" ) },
         { keycode::f17,       translate_marker_context( "key name", "F17" ) },
         { keycode::f18,       translate_marker_context( "key name", "F18" ) },
         { keycode::f19,       translate_marker_context( "key name", "F19" ) },
         { keycode::f20,       translate_marker_context( "key name", "F20" ) },
         { keycode::f21,       translate_marker_context( "key name", "F21" ) },
         { keycode::f22,       translate_marker_context( "key name", "F22" ) },
         { keycode::f23,       translate_marker_context( "key name", "F23" ) },
         { keycode::f24,       translate_marker_context( "key name", "F24" ) },
     };
     for( const auto &v : keyboard_code_keycode_pair ) {
         add_keyboard_code_keycode_pair( v.first, v.second );
     }
 
     add_gamepad_keycode_pair( JOY_LEFT,      translate_marker_context( "key name", "JOY_LEFT" ) );
     add_gamepad_keycode_pair( JOY_RIGHT,     translate_marker_context( "key name", "JOY_RIGHT" ) );
     add_gamepad_keycode_pair( JOY_UP,        translate_marker_context( "key name", "JOY_UP" ) );
     add_gamepad_keycode_pair( JOY_DOWN,      translate_marker_context( "key name", "JOY_DOWN" ) );
     add_gamepad_keycode_pair( JOY_LEFTUP,    translate_marker_context( "key name", "JOY_LEFTUP" ) );
     add_gamepad_keycode_pair( JOY_LEFTDOWN,  translate_marker_context( "key name", "JOY_LEFTDOWN" ) );
     add_gamepad_keycode_pair( JOY_RIGHTUP,   translate_marker_context( "key name", "JOY_RIGHTUP" ) );
     add_gamepad_keycode_pair( JOY_RIGHTDOWN, translate_marker_context( "key name", "JOY_RIGHTDOWN" ) );
 
     add_gamepad_keycode_pair( JOY_0,         translate_marker_context( "key name", "JOY_0" ) );
     add_gamepad_keycode_pair( JOY_1,         translate_marker_context( "key name", "JOY_1" ) );
     add_gamepad_keycode_pair( JOY_2,         translate_marker_context( "key name", "JOY_2" ) );
     add_gamepad_keycode_pair( JOY_3,         translate_marker_context( "key name", "JOY_3" ) );


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        std::string name( 1, c );
        add_keyboard_char_keycode_pair( c, name );
        add_keyboard_code_keycode_pair( c, name );
    }

    add_keyboard_char_keycode_pair( '\t',          translate_marker_context( "key name", "TAB" ) );
    add_keyboard_char_keycode_pair( KEY_BTAB,      translate_marker_context( "key name", "BACKTAB" ) );
    add_keyboard_char_keycode_pair( ' ',           translate_marker_context( "key name", "SPACE" ) );
    add_keyboard_char_keycode_pair( KEY_UP,        translate_marker_context( "key name", "UP" ) );
    add_keyboard_char_keycode_pair( KEY_DOWN,      translate_marker_context( "key name", "DOWN" ) );
    add_keyboard_char_keycode_pair( KEY_LEFT,      translate_marker_context( "key name", "LEFT" ) );
    add_keyboard_char_keycode_pair( KEY_RIGHT,     translate_marker_context( "key name", "RIGHT" ) );
    add_keyboard_char_keycode_pair( KEY_NPAGE,     translate_marker_context( "key name", "NPAGE" ) );
    add_keyboard_char_keycode_pair( KEY_PPAGE,     translate_marker_context( "key name", "PPAGE" ) );
    add_keyboard_char_keycode_pair( KEY_ESCAPE,    translate_marker_context( "key name", "ESC" ) );
    add_keyboard_char_keycode_pair( KEY_BACKSPACE,
                                    translate_marker_context( "key name", "BACKSPACE" ) );
    add_keyboard_char_keycode_pair( KEY_HOME,      translate_marker_context( "key name", "HOME" ) );
    add_keyboard_char_keycode_pair( KEY_BREAK,     translate_marker_context( "key name", "BREAK" ) );
    add_keyboard_char_keycode_pair( KEY_END,       translate_marker_context( "key name", "END" ) );
    add_keyboard_char_keycode_pair( '\n',          translate_marker_context( "key name", "RETURN" ) );

    // function keys, as defined by ncurses
    for( int i = F_KEY_NUM_BEG; i <= F_KEY_NUM_END; i++ ) {
        // not marked for translation here, but specially handled in get_keyname so
        // it gets properly translated.
        add_keyboard_char_keycode_pair( KEY_F( i ), string_format( "F%d", i ) );
    }

    static const std::vector<std::pair<int, std::string>> keyboard_code_keycode_pair = {
        { keycode::backspace, translate_marker_context( "key name", "BACKSPACE" ) },
        { keycode::tab,       translate_marker_context( "key name", "TAB" ) },
        { keycode::return_,   translate_marker_context( "key name", "RETURN" ) },
        { keycode::escape,    translate_marker_context( "key name", "ESC" ) },
        { keycode::space,     translate_marker_context( "key name", "SPACE" ) },
        { keycode::f1,        translate_marker_context( "key name", "F1" ) },
        { keycode::f2,        translate_marker_context( "key name", "F2" ) },
        { keycode::f3,        translate_marker_context( "key name", "F3" ) },
        { keycode::f4,        translate_marker_context( "key name", "F4" ) },
        { keycode::f5,        translate_marker_context( "key name", "F5" ) },
        { keycode::f6,        translate_marker_context( "key name", "F6" ) },
        { keycode::f7,        translate_marker_context( "key name", "F7" ) },
        { keycode::f8,        translate_marker_context( "key name", "F8" ) },
        { keycode::f9,        translate_marker_context( "key name", "F9" ) },
        { keycode::f10,       translate_marker_context( "key name", "F10" ) },
        { keycode::f11,       translate_marker_context( "key name", "F11" ) },
        { keycode::f12,       translate_marker_context( "key name", "F12" ) },
        { keycode::ppage,     translate_marker_context( "key name", "PPAGE" ) },
        { keycode::home,      translate_marker_context( "key name", "HOME" ) },
        { keycode::end,       translate_marker_context( "key name", "END" ) },
        { keycode::npage,     translate_marker_context( "key name", "NPAGE" ) },
        { keycode::right,     translate_marker_context( "key name", "RIGHT" ) },
        { keycode::left,      translate_marker_context( "key name", "LEFT" ) },
        { keycode::down,      translate_marker_context( "key name", "DOWN" ) },
        { keycode::up,        translate_marker_context( "key name", "UP" ) },
        { keycode::kp_divide, translate_marker_context( "key name", "KEYPAD_DIVIDE" ) },
        { keycode::kp_multiply, translate_marker_context( "key name", "KEYPAD_MULTIPLY" ) },
        { keycode::kp_minus,  translate_marker_context( "key name", "KEYPAD_MINUS" ) },
        { keycode::kp_plus,   translate_marker_context( "key name", "KEYPAD_PLUS" ) },
        { keycode::kp_enter,  translate_marker_context( "key name", "KEYPAD_ENTER" ) },
        { keycode::kp_1,      translate_marker_context( "key name", "KEYPAD_1" ) },
        { keycode::kp_2,      translate_marker_context( "key name", "KEYPAD_2" ) },
        { keycode::kp_3,      translate_marker_context( "key name", "KEYPAD_3" ) },
        { keycode::kp_4,      translate_marker_context( "key name", "KEYPAD_4" ) },
        { keycode::kp_5,      translate_marker_context( "key name", "KEYPAD_5" ) },
        { keycode::kp_6,      translate_marker_context( "key name", "KEYPAD_6" ) },
        { keycode::kp_7,      translate_marker_context( "key name", "KEYPAD_7" ) },
        { keycode::kp_8,      translate_marker_context( "key name", "KEYPAD_8" ) },
        { keycode::kp_9,      translate_marker_context( "key name", "KEYPAD_9" ) },
        { keycode::kp_0,      translate_marker_context( "key name", "KEYPAD_0" ) },
        { keycode::kp_period, translate_marker_context( "key name", "KEYPAD_PERIOD" ) },
        { keycode::f13,       translate_marker_context( "key name", "F13" ) },
        { keycode::f14,       translate_marker_context( "key name", "F14" ) },
        { keycode::f15,       translate_marker_context( "key name", "F15" ) },
        { keycode::f16,       translate_marker_context( "key name", "F16" ) },
        { keycode::f17,       translate_marker_context( "key name", "F17" ) },
        { keycode::f18,       translate_marker_context( "key name", "F18" ) },
        { keycode::f19,       translate_marker_context( "key name", "F19" ) },
        { keycode::f20,       translate_marker_context( "key name", "F20" ) },
        { keycode::f21,       translate_marker_context( "key name", "F21" ) },
        { keycode::f22,       translate_marker_context( "key name", "F22" ) },
        { keycode::f23,       translate_marker_context( "key name", "F23" ) },
        { keycode::f24,       translate_marker_context( "key name", "F24" ) },
    };
    for( const auto &v : keyboard_code_keycode_pair ) {
        add_keyboard_code_keycode_pair( v.first, v.second );
    }

    add_gamepad_keycode_pair( JOY_LEFT,      translate_marker_context( "key name", "JOY_LEFT" ) );
    add_gamepad_keycode_pair( JOY_RIGHT,     translate_marker_context( "key name", "JOY_RIGHT" ) );
    add_gamepad_keycode_pair( JOY_UP,        translate_marker_context( "key name", "JOY_UP" ) );
    add_gamepad_keycode_pair( JOY_DOWN,      translate_marker_context( "key name", "JOY_DOWN" ) );
    add_gamepad_keycode_pair( JOY_LEFTUP,    translate_marker_context( "key name", "JOY_LEFTUP" ) );
    add_gamepad_keycode_pair( JOY_LEFTDOWN,  translate_marker_context( "key name", "JOY_LEFTDOWN" ) );
    add_gamepad_keycode_pair( JOY_RIGHTUP,   translate_marker_context( "key name", "JOY_RIGHTUP" ) );
    add_gamepad_keycode_pair( JOY_RIGHTDOWN, translate_marker_context( "key name", "JOY_RIGHTDOWN" ) );

    add_gamepad_keycode_pair( JOY_0,         translate_marker_context( "key name", "JOY_0" ) );
    add_gamepad_keycode_pair( JOY_1,         translate_marker_context( "key name", "JOY_1" ) );
    add_gamepad_keycode_pair( JOY_2,         translate_marker_context( "key name", "JOY_2" ) );
    add_gamepad_keycode_pair( JOY_3,         translate_marker_context( "key name", "JOY_3" ) );
    add_gamepad_keycode_pair( JOY_4,         translate_marker_context( "key name", "JOY_4" ) );
    add_gamepad_keycode_pair( JOY_5,         translate_marker_context( "key name", "JOY_5" ) );
    add_gamepad_keycode_pair( JOY_6,         translate_marker_context( "key name", "JOY_6" ) );
    add_gamepad_keycode_pair( JOY_7,         translate_marker_context( "key name", "JOY_7" ) );

    add_mouse_keycode_pair( MOUSE_BUTTON_LEFT,  translate_marker_context( "key name", "MOUSE_LEFT" ) );
    add_mouse_keycode_pair( MOUSE_BUTTON_RIGHT, translate_marker_context( "key name", "MOUSE_RIGHT" ) );
    add_mouse_keycode_pair( SCROLLWHEEL_UP,     translate_marker_context( "key name", "SCROLL_UP" ) );
    add_mouse_keycode_pair( SCROLLWHEEL_DOWN,   translate_marker_context( "key name", "SCROLL_DOWN" ) );
    add_mouse_keycode_pair( MOUSE_MOVE,         translate_marker_context( "key name", "MOUSE_MOVE" ) );
}

int input_manager::get_keycode( const input_event_t inp_type, const std::string &name ) const
{
    const t_name_to_key_map *map = nullptr;
    switch( inp_type ) {
        default:
            break;
        case input_event_t::keyboard_char:
            map = &keyboard_char_keyname_to_keycode;
            break;
        case input_event_t::keyboard_code:
            map = &keyboard_code_keyname_to_keycode;
            break;
        case input_event_t::gamepad:
            map = &gamepad_keyname_to_keycode;
            break;
        case input_event_t::mouse:
            map = &mouse_keyname_to_keycode;
            break;
    }
    if( map ) {
        const auto it = map->find( name );
        if( it != map->end() ) {
            return it->second;
        }

```


## base: 342170a:format.cpp

commit 342170a42790353b03bbc116cfa83e70c4bd4487 (2019-12-30): Conserve escape sequences in json formatter & add json formatter to CMake lists
file: tools/format/format.cpp

### The change
```
diff --git a/tools/format/format.cpp b/tools/format/format.cpp
index 320c7f2aa3..06b1e45446 100644
--- a/tools/format/format.cpp
+++ b/tools/format/format.cpp
@@ -67,62 +67,70 @@ static void format_collection( JsonIn &jsin, JsonOut &jsout, int depth,
         int in_start_pos = jsin.tell();
         bool ate_seperator = jsin.get_ate_separator();
         int out_start_pos = jsout.tell();
         bool need_separator = jsout.get_need_separator();
         write_func( jsin, jsout, depth, false );
         if( jsout.tell() - out_start_pos <= 120 ) {
             // Line is short enough, so we're done.
             return;
         } else {
             // Reset jsin and jsout to their initial state,
             // and we'll serialize while forcing wrapping.
             jsin.seek( in_start_pos );
             jsin.set_ate_separator( ate_seperator );
             jsout.seek( out_start_pos );
             if( need_separator ) {
                 jsout.set_need_separator();
             }
         }
     }
     write_func( jsin, jsout, depth, true );
 }
 
 static void format( JsonIn &jsin, JsonOut &jsout, int depth, bool force_wrap )
 {
     depth++;
     if( jsin.test_array() ) {
         format_collection( jsin, jsout, depth, write_array, force_wrap );
     } else if( jsin.test_object() ) {
         format_collection( jsin, jsout, depth, write_object, force_wrap );
     } else if( jsin.test_string() ) {
-        std::string str = jsin.get_string();
-        jsout.write( str );
+        // The string may contain escape sequences which we want to keep in the output.
+        const int start_pos = jsin.tell();
+        jsin.get_string();
+        const int end_pos = jsin.tell();
+        std::string str = jsin.substr( start_pos, end_pos - start_pos );
+        str = str.substr( str.find( '"' ) );
+        str = str.substr( 0, str.rfind( '"' ) + 1 );
+        jsout.write_separator();
+        *jsout.get_stream() << str;
+        jsout.set_need_separator();
     } else if( jsin.test_number() ) {
         // Have to introspect into the string to distinguish integers from floats.
         // Otherwise they won't serialize correctly.
         const int start_pos = jsin.tell();
         double num = jsin.get_float();
         const int end_pos = jsin.tell();
         std::string str_form = jsin.substr( start_pos, end_pos - start_pos );
         if( str_form.find( '.' ) == std::string::npos ) {
             jsout.write( static_cast<long>( num ) );
         } else {
             // This is QUITE insane, but as far as I can tell there is NO way to configure
             // an ostream to output a float/double meeting two constraints:
             // Always emit a decimal point (and single trailing 0 after a bare decimal point).
             // Don't emit trailing zeroes otherwise.
             std::string double_str = std::to_string( num );
             double_str.erase( double_str.find_last_not_of( '0' ) + 1, std::string::npos );
             if( double_str.back() == '.' ) {
                 double_str += "0";
             }
             jsout.write_separator();
             *jsout.get_stream() << double_str;
             jsout.set_need_separator();
         }
         jsin.seek( end_pos );
     } else if( jsin.test_bool() ) {
         bool tf = jsin.get_bool();
         jsout.write( tf );
     } else if( jsin.test_null() ) {
         jsout.write_null();
     } else {

```


## base: d1cf1ef:game_inventory.cpp

commit d1cf1ef33faa274e9ec90c8db4a7835aa413f0a2 (2020-05-06): adjust insert menu to support multiple items
file: src/game_inventory.cpp

### The change
```
diff --git a/src/game_inventory.cpp b/src/game_inventory.cpp
index 03e7ac3243..d47ea9cabf 100644
--- a/src/game_inventory.cpp
+++ b/src/game_inventory.cpp
@@ -1238,82 +1238,113 @@ class weapon_inventory_preset: public inventory_selector_preset
         std::string get_damage_string( float damage, bool display_zeroes = false ) const {
             return damage ||
                    display_zeroes ? string_format( "<color_yellow>%g</color>", damage ) : std::string();
         }
 
         const player &p;
 };
 
 item_location game_menus::inv::wield( avatar &you )
 {
     return inv_internal( you, weapon_inventory_preset( you ), _( "Wield item" ), 1,
                          _( "You have nothing to wield." ) );
 }
 
 class holster_inventory_preset: public weapon_inventory_preset
 {
     public:
         holster_inventory_preset( const player &p, const holster_actor &actor, const item &holster ) :
             weapon_inventory_preset( p ), actor( actor ), holster( holster ) {
         }
 
         bool is_shown( const item_location &loc ) const override {
             return actor.can_holster( holster, *loc );
         }
 
     private:
         const holster_actor &actor;
         const item &holster;
 };
 
-item_location game_menus::inv::holster( player &p, item_location holster )
+drop_locations game_menus::inv::holster( player &p, item_location holster )
 {
     const std::string holster_name = holster->tname( 1, false );
     const use_function *use = holster->type->get_use( "holster" );
     const holster_actor *actor = use == nullptr ? nullptr : dynamic_cast<const holster_actor *>
                                  ( use->get_actor_ptr() );
 
     const std::string title = ( actor ? actor->holster_prompt.empty() : true )
                               ? string_format( _( "Put item into %s" ), holster->tname() )
                               : _( actor->holster_prompt );
     const std::string hint = string_format( _( "Choose an item to put into your %s" ),
                                             holster_name );
 
-    item_location_filter holster_filter = [&holster]( const item_location it ) {
-        if( it.where() == item_location::type::container && it.parent_item() == holster ) {
-            return false;
+    inventory_holster_preset holster_preset( holster );
+
+    inventory_drop_selector insert_menu( p, holster_preset, _( "ITEMS TO INSERT" ) );
+    insert_menu.add_character_items( p );
+    insert_menu.add_map_items( p.pos() );
+    insert_menu.add_vehicle_items( p.pos() );
+    insert_menu.set_display_stats( false );
+
+    insert_menu.set_title( string_format( _( "Insert items into %s" ), holster->tname() ) );
+
+    return insert_menu.execute();
+}
+
+void game_menus::inv::insert_items( avatar &you, item_location holster )
+{
+    drop_locations holstered_list = game_menus::inv::holster( you, holster );
+    for( drop_location holstered_item : holstered_list ) {
+        item &it = *holstered_item.first;
+        bool success = false;
+        if( !it.count_by_charges() || it.count() == holstered_item.second ) {
+            if( holster->can_contain( it ) ) {
+                holster->put_in( it, item_pocket::pocket_type::CONTAINER );
+                holstered_item.first.remove_item();
+                success = true;
+            }
+        } else {
+            item item_copy( it );
+            item_copy.charges = holstered_item.second;
+            if( holster->can_contain( item_copy ) ) {
+                holster->put_in( it, item_pocket::pocket_type::CONTAINER );
+                it.charges -= holstered_item.second;
+                success = true;
+            }
         }
-        return it != holster && holster->can_contain( *it );
-    };
-    return game_menus::inv::titled_filter_menu( holster_filter, *p.as_avatar(), title,
-            string_format( _( "You have no items you could put into your %s." ),
-                           holster_name ) );
+
+        if( !success ) {
+            you.add_msg_if_player( string_format(
+                                       _( "Could not put %s into %s, aborting." ), it.tname(), holster->tname() ) );
+        }
+    }
 }
 
 class saw_barrel_inventory_preset: public weapon_inventory_preset
 {
     public:
         saw_barrel_inventory_preset( const player &p, const item &tool, const saw_barrel_actor &actor ) :
             weapon_inventory_preset( p ), p( p ), tool( tool ), actor( actor ) {
         }
 
         bool is_shown( const item_location &loc ) const override {
             return loc->is_gun();
         }
 
         std::string get_denial( const item_location &loc ) const override {
             const auto ret = actor.can_use_on( p, tool, *loc );
 
             if( !ret.success() ) {
                 return trim_punctuation_marks( ret.str() );
             }
 
             return std::string();
         }
 
     private:
         const player &p;
         const item &tool;
         const saw_barrel_actor &actor;
 };
 
 class salvage_inventory_preset: public inventory_selector_preset


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        bool is_shown( const item_location &loc ) const override {
            return actor.can_holster( holster, *loc );
        }

    inventory_holster_preset holster_preset( holster );

    inventory_drop_selector insert_menu( p, holster_preset, _( "ITEMS TO INSERT" ) );
    insert_menu.add_character_items( p );
    insert_menu.add_map_items( p.pos() );
    insert_menu.add_vehicle_items( p.pos() );
    insert_menu.set_display_stats( false );

    insert_menu.set_title( string_format( _( "Insert items into %s" ), holster->tname() ) );

    return insert_menu.execute();
}

void game_menus::inv::insert_items( avatar &you, item_location holster )
{
    drop_locations holstered_list = game_menus::inv::holster( you, holster );
    for( drop_location holstered_item : holstered_list ) {
        item &it = *holstered_item.first;
        bool success = false;
        if( !it.count_by_charges() || it.count() == holstered_item.second ) {
            if( holster->can_contain( it ) ) {
                holster->put_in( it, item_pocket::pocket_type::CONTAINER );
                holstered_item.first.remove_item();
                success = true;
            }
        } else {
            item item_copy( it );
            item_copy.charges = holstered_item.second;
            if( holster->can_contain( item_copy ) ) {
                holster->put_in( it, item_pocket::pocket_type::CONTAINER );
                it.charges -= holstered_item.second;
                success = true;
            }
        }

        if( !success ) {
            you.add_msg_if_player( string_format(
                                       _( "Could not put %s into %s, aborting." ), it.tname(), holster->tname() ) );
        }
    }

    inventory_drop_selector insert_menu( p, holster_preset, _( "ITEMS TO INSERT" ) );
    insert_menu.add_character_items( p );
    insert_menu.add_map_items( p.pos() );
    insert_menu.add_vehicle_items( p.pos() );
    insert_menu.set_display_stats( false );

    insert_menu.set_title( string_format( _( "Insert items into %s" ), holster->tname() ) );

    return insert_menu.execute();
}

void game_menus::inv::insert_items( avatar &you, item_location holster )
{
    drop_locations holstered_list = game_menus::inv::holster( you, holster );
    for( drop_location holstered_item : holstered_list ) {
        item &it = *holstered_item.first;
        bool success = false;
        if( !it.count_by_charges() || it.count() == holstered_item.second ) {
            if( holster->can_contain( it ) ) {
                holster->put_in( it, item_pocket::pocket_type::CONTAINER );
                holstered_item.first.remove_item();
                success = true;
            }
        } else {
            item item_copy( it );
            item_copy.charges = holstered_item.second;
            if( holster->can_contain( item_copy ) ) {
                holster->put_in( it, item_pocket::pocket_type::CONTAINER );
                it.charges -= holstered_item.second;
                success = true;
            }
        }

        if( !success ) {
            you.add_msg_if_player( string_format(
                                       _( "Could not put %s into %s, aborting." ), it.tname(), holster->tname() ) );
        }
    }

            item item_copy( it );
            item_copy.charges = holstered_item.second;
            if( holster->can_contain( item_copy ) ) {
                holster->put_in( it, item_pocket::pocket_type::CONTAINER );
                it.charges -= holstered_item.second;
                success = true;
            }

```


## base: 0ba77f4:creature_tracker.cpp

commit 0ba77f42e629407c5bde02663d67fb7863836403 (2024-05-16): template instantiation resolution
file: src/creature_tracker.cpp

### The change
```
diff --git a/src/creature_tracker.cpp b/src/creature_tracker.cpp
index 55e0ae599e..f9224a1f50 100644
--- a/src/creature_tracker.cpp
+++ b/src/creature_tracker.cpp
@@ -425,48 +425,57 @@ void creature_tracker::flood_fill_zone( const Creature &origin )
     }
 }
 
 template<typename T>
 const T *creature_tracker::creature_at( const tripoint &p, bool allow_hallucination ) const
 {
     return creature_at<T>( get_map().getglobal( p ), allow_hallucination );
 }
 
 template<typename T>
 const T *creature_tracker::creature_at( const tripoint_bub_ms &p, bool allow_hallucination ) const
 {
     return creature_at<T>( get_map().getglobal( p ), allow_hallucination );
 }
 
 template<typename T>
 const T *creature_tracker::creature_at( const tripoint_abs_ms &p, bool allow_hallucination ) const
 {
     return const_cast<creature_tracker *>( this )->creature_at<T>( p, allow_hallucination );
 }
 
 template const monster *creature_tracker::creature_at<monster>( const tripoint &, bool ) const;
 template const monster *creature_tracker::creature_at<monster>( const tripoint_bub_ms &,
         bool ) const;
 template const monster *creature_tracker::creature_at<monster>( const tripoint_abs_ms &,
         bool ) const;
 template monster *creature_tracker::creature_at<monster>( const tripoint &, bool );
 template monster *creature_tracker::creature_at<monster>( const tripoint_bub_ms &, bool );
 template monster *creature_tracker::creature_at<monster>( const tripoint_abs_ms &, bool );
 template const npc *creature_tracker::creature_at<npc>( const tripoint &, bool ) const;
+template const npc *creature_tracker::creature_at<npc>( const tripoint_bub_ms &, bool ) const;
 template const npc *creature_tracker::creature_at<npc>( const tripoint_abs_ms &, bool ) const;
 template npc *creature_tracker::creature_at<npc>( const tripoint &, bool );
+template npc *creature_tracker::creature_at<npc>( const tripoint_bub_ms &, bool );
 template npc *creature_tracker::creature_at<npc>( const tripoint_abs_ms &, bool );
 template const avatar *creature_tracker::creature_at<avatar>( const tripoint &, bool ) const;
+template const avatar *creature_tracker::creature_at<avatar>( const tripoint_bub_ms &, bool ) const;
 template const avatar *creature_tracker::creature_at<avatar>( const tripoint_abs_ms &, bool ) const;
 template avatar *creature_tracker::creature_at<avatar>( const tripoint &, bool );
+template avatar *creature_tracker::creature_at<avatar>( const tripoint_bub_ms &, bool );
 template avatar *creature_tracker::creature_at<avatar>( const tripoint_abs_ms &, bool );
 template const Character *creature_tracker::creature_at<Character>( const tripoint &, bool ) const;
+template const Character *creature_tracker::creature_at<Character>( const tripoint_bub_ms &,
+        bool ) const;
 template const Character *creature_tracker::creature_at<Character>( const tripoint_abs_ms &,
         bool ) const;
 template Character *creature_tracker::creature_at<Character>( const tripoint &, bool );
+template Character *creature_tracker::creature_at<Character>( const tripoint_bub_ms &, bool );
 template Character *creature_tracker::creature_at<Character>( const tripoint_abs_ms &, bool );
 template const Creature *creature_tracker::creature_at<Creature>( const tripoint &, bool ) const;
+template const Creature *creature_tracker::creature_at<Creature>( const tripoint_bub_ms &,
+        bool ) const;
 template const Creature *creature_tracker::creature_at<Creature>( const tripoint_abs_ms &,
         bool ) const;
 template Creature *creature_tracker::creature_at<Creature>( const tripoint &, bool );
 template Creature *creature_tracker::creature_at<Creature>( const tripoint_bub_ms &, bool );
 template Creature *creature_tracker::creature_at<Creature>( const tripoint_abs_ms &, bool );

```


## base: bfaee8a:mapdata.cpp

commit bfaee8a55f91bc1a1d9190339c4fde94171ac233 (2025-02-06): Add myself as No Hope maintainer, minor reorganisation/clean up (#79547)
file: src/mapdata.cpp

### The change
```
diff --git a/src/mapdata.cpp b/src/mapdata.cpp
index e53f516f3e..660fe884eb 100644
--- a/src/mapdata.cpp
+++ b/src/mapdata.cpp
@@ -830,89 +830,103 @@ void map_data_common_t::set_flag( const std::string &flag )
 }
 
 void map_data_common_t::set_flag( const ter_furn_flag flag )
 {
     flags.insert( io::enum_to_string<ter_furn_flag>( flag ) );
     bitflags.set( flag );
     transparent |= flag == ter_furn_flag::TFLAG_TRANSPARENT || flag == ter_furn_flag::TFLAG_TRANSLUCENT;
 }
 
 void map_data_common_t::unset_flag( const std::string &flag )
 {
     if( auto it_flag = flags.find( flag ); it_flag != flags.end() ) {
         flags.erase( it_flag );
     } //else return false?
     std::optional<ter_furn_flag> f = io::string_to_enum_optional<ter_furn_flag>( flag );
     if( f.has_value() ) {
         bitflags.reset( f.value() );
         if( transparent ) {
             transparent = f.value() != ter_furn_flag::TFLAG_TRANSPARENT;
         }
     }
 }
 
 void map_data_common_t::unset_flags()
 {
     flags.clear();
     bitflags.reset();
     transparent = false; //?
 }
 
-void map_data_common_t::set_connect_groups( const std::vector<std::string>
-        &connect_groups_vec )
+void map_data_common_t::set_connect_groups( const std::vector<std::string> &connect_groups_vec )
 {
     set_groups( connect_groups, connect_groups_vec );
 }
 
+void map_data_common_t::unset_connect_groups( const std::vector<std::string> &connect_groups_vec )
+{
+    set_groups( connect_groups, connect_groups_vec, true );
+}
+
 void map_data_common_t::set_connects_to( const std::vector<std::string> &connect_groups_vec )
 {
     set_groups( connect_to_groups, connect_groups_vec );
 }
 
+void map_data_common_t::unset_connects_to( const std::vector<std::string> &connect_groups_vec )
+{
+    set_groups( connect_to_groups, connect_groups_vec, true );
+}
+
 void map_data_common_t::set_rotates_to( const std::vector<std::string> &connect_groups_vec )
 {
     set_groups( rotate_to_groups, connect_groups_vec );
 }
 
+void map_data_common_t::unset_rotates_to( const std::vector<std::string> &connect_groups_vec )
+{
+    set_groups( rotate_to_groups, connect_groups_vec, true );
+}
+
 void map_data_common_t::set_groups( std::bitset<NUM_TERCONN> &bits,
-                                    const std::vector<std::string> &connect_groups_vec )
+                                    const std::vector<std::string> &connect_groups_vec, bool unset )
 {
     for( const std::string &group : connect_groups_vec ) {
         if( group.empty() ) {
             debugmsg( "Can't use empty string for terrain groups" );
             continue;
         }
         std::string grp = group;
-        bool remove = false;
+        bool remove = unset;
         if( grp.at( 0 ) == '~' ) {
             grp = grp.substr( 1 );
-            remove = true;
+            remove = !remove;
         }
         const auto it = ter_connects_map.find( grp );
         if( it != ter_connects_map.end() ) {
             if( remove ) {
                 bits.reset( it->second.index );
             } else {
                 bits.set( it->second.index );
             }
         } else {
             debugmsg( "can't find terrain group %s", group.c_str() );
         }
     }
 }
 
 ter_id t_null;
 
 void set_ter_ids()
 {
     t_null = ter_id( "t_null" );
 
     for( const ter_t &elem : terrain_data.get_all() ) {
         ter_t &ter = const_cast<ter_t &>( elem );
         if( ter.trap_id_str.empty() ) {
             ter.trap = tr_null;
         } else {
             ter.trap = trap_str_id( ter.trap_id_str );
         }
     }
 }
 
@@ -1000,66 +1014,84 @@ void map_data_common_t::load( const JsonObject &jo, const std::string &src )
         set_rotates_to( jo.get_as_string_array( "rotates_to" ) );
     }
     optional( jo, was_loaded, "coverage", coverage );
     optional( jo, was_loaded, "curtain_transform", curtain_transform );
     optional( jo, was_loaded, "emissions", emissions );
 
     if( jo.has_string( "examine_action" ) ) {
         examine_actor = nullptr;
         examine_func = iexamine_functions_from_string( jo.get_string( "examine_action" ) );
     } else if( jo.has_object( "examine_action" ) ) {
         JsonObject data = jo.get_object( "examine_action" );
         examine_actor = iexamine_actor_from_jsobj( data );
         examine_actor->load( data, src );
         examine_func = iexamine_functions_from_string( "invalid" );
     } else if( !was_loaded ) {
         examine_actor = nullptr;
         examine_func = iexamine_functions_from_string( "none" );
     }
 
     if( was_loaded && jo.has_member( "flags" ) ) {
         unset_flags();
     }
     for( auto &flag : jo.get_string_array( "flags" ) ) {
         set_flag( flag );
     }
     if( was_loaded && jo.has_member( "extend" ) ) {
         JsonObject joe = jo.get_object( "extend" );
         for( auto &flag : joe.get_string_array( "flags" ) ) {
             set_flag( flag );
         }
+        if( joe.has_member( "connect_groups" ) ) {
+            set_connect_groups( joe.get_as_string_array( "connect_groups" ) );
+        }
+        if( joe.has_member( "connects_to" ) ) {
+            set_connect_groups( joe.get_as_string_array( "connects_to" ) );
+        }
+        if( joe.has_member( "rotates_to" ) ) {
+            set_connect_groups( joe.get_as_string_array( "rotates_to" ) );
+        }
     }
     if( was_loaded && jo.has_member( "delete" ) ) {
         JsonObject jod = jo.get_object( "delete" );
         for( auto &flag : jod.get_string_array( "flags" ) ) {
             unset_flag( flag );
         }
+        if( jod.has_member( "connect_groups" ) ) {
+            unset_connect_groups( jod.get_as_string_array( "connect_groups" ) );
+        }
+        if( jod.has_member( "connects_to" ) ) {
+            unset_connect_groups( jod.get_as_string_array( "connects_to" ) );
+        }
+        if( jod.has_member( "rotates_to" ) ) {
+            unset_connect_groups( jod.get_as_string_array( "rotates_to" ) );
+        }
     }
 
     if( jo.has_array( "harvest_by_season" ) ) {
         for( JsonObject harvest_jo : jo.get_array( "harvest_by_season" ) ) {
             auto season_strings = harvest_jo.get_tags( "seasons" );
             std::set<season_type> seasons;
             std::transform( season_strings.begin(), season_strings.end(), std::inserter( seasons,
                             seasons.begin() ), io::string_to_enum<season_type> );
 
             harvest_id hl;
             harvest_jo.read( "id", hl );
 
             for( season_type s : seasons ) {
                 harvest_by_season[ s ] = hl;
             }
         }
     }
 
     if( jo.has_object( "liquid_source" ) ) {
         JsonObject liquid_source = jo.get_object( "liquid_source" );
         mandatory( liquid_source, was_loaded, "id", liquid_source_item_id );
         optional( liquid_source, was_loaded, "min_temp", liquid_source_min_temp );
         if( liquid_source.has_int( "count" ) ) {
             mandatory( liquid_source, was_loaded, "count", liquid_source_count.first );
             mandatory( liquid_source, was_loaded, "count", liquid_source_count.second );
         } else if( liquid_source.has_array( "count" ) ) {
             JsonArray ja = liquid_source.get_array( "count" );
             liquid_source_count = { ja.get_int( 0 ), ja.get_int( 1 ) };
         }
     }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void load_terrain( const JsonObject &jo, const std::string &src )
{
    if( terrain_data.empty() ) { // TODO: This shouldn't live here
        terrain_data.insert( null_terrain_t() );
    }
    terrain_data.load( jo, src );
}

void init_mapdata()
{
    add_actor( std::make_unique<appliance_convert_examine_actor>() );
    add_actor( std::make_unique<cardreader_examine_actor>() );
    add_actor( std::make_unique<eoc_examine_actor>() );
}

```


## base: 9649766:character.cpp

commit 96497661b9a8cbfb74bf72ad212911c85b82fa2e (2021-08-08): Show exactly which traits are conflicting with the selected trait at character creation (#50001)
file: src/character.cpp

### The change
```
diff --git a/src/character.cpp b/src/character.cpp
index dd9f03823b..5322b64ef8 100644
--- a/src/character.cpp
+++ b/src/character.cpp
@@ -11774,73 +11774,79 @@ void Character::on_effect_int_change( const efftype_id &eid, int intensity, cons
     }
 
     morale->on_effect_int_change( eid, intensity, bp );
 }
 
 void Character::on_mutation_gain( const trait_id &mid )
 {
     morale->on_mutation_gain( mid );
     magic->on_mutation_gain( mid, *this );
     update_type_of_scent( mid );
     recalculate_enchantment_cache(); // mutations can have enchantments
     effect_on_conditions::process_reactivate();
 }
 
 void Character::on_mutation_loss( const trait_id &mid )
 {
     morale->on_mutation_loss( mid );
     magic->on_mutation_loss( mid );
     update_type_of_scent( mid, false );
     recalculate_enchantment_cache(); // mutations can have enchantments
     effect_on_conditions::process_reactivate();
 }
 
 void Character::on_stat_change( const std::string &stat, int value )
 {
     morale->on_stat_change( stat, value );
 }
 
 bool Character::has_opposite_trait( const trait_id &flag ) const
 {
+    return !get_opposite_traits( flag ).empty();
+}
+
+std::unordered_set<trait_id> Character::get_opposite_traits( const trait_id &flag ) const
+{
+    std::unordered_set<trait_id> traits;
     for( const trait_id &i : flag->cancels ) {
         if( has_trait( i ) ) {
-            return true;
+            traits.insert( i );
         }
     }
     for( const std::pair<const trait_id, trait_data> &mut : my_mutations ) {
         for( const trait_id &canceled_trait : mut.first->cancels ) {
             if( canceled_trait == flag ) {
-                return true;
+                traits.insert( mut.first );
             }
         }
     }
-    return false;
+    return traits;
 }
 
 int Character::adjust_for_focus( int amount ) const
 {
     int effective_focus = get_focus();
     effective_focus = enchantment_cache->modify_value( enchant_vals::mod::LEARNING_FOCUS,
                       effective_focus );
     effective_focus += ( get_int() - get_option<int>( "INT_BASED_LEARNING_BASE_VALUE" ) ) *
                        get_option<int>( "INT_BASED_LEARNING_FOCUS_ADJUSTMENT" );
     effective_focus = std::max( effective_focus, 1 );
     return effective_focus * std::min( amount, 1000 );
 }
 
 std::set<tripoint> Character::get_path_avoid() const
 {
     std::set<tripoint> ret;
     for( npc &guy : g->all_npcs() ) {
         if( sees( guy ) ) {
             ret.insert( guy.pos() );
         }
     }
 
     // TODO: Add known traps in a way that doesn't destroy performance
 
     return ret;
 }
 
 const pathfinding_settings &Character::get_pathfinding_settings() const
 {
     return *path_settings;

```


## base: f59c85b:overmap_highway.cpp

commit f59c85b10d79578bbd170e05d7979ac5114c009a (2025-07-10): stricter two-bend paths
file: src/overmap_highway.cpp

### The change
```
diff --git a/src/overmap_highway.cpp b/src/overmap_highway.cpp
index 593a900900..f73c6ef8ce 100644
--- a/src/overmap_highway.cpp
+++ b/src/overmap_highway.cpp
@@ -166,108 +166,123 @@ tripoint_om_omt overmap::find_highway_intersection_point( const overmap_special_
 /**
 * draws highway from p1 to p2
 * dir1/dir2 are the directions from which p1/p2 are being drawn
 * e.g. from west edge of OM to south edge would be 3/2
 * connecting p1 to p2 may have no more than 2 bends
 */
 Highway_path overmap::place_highway_reserved_path( const tripoint_om_omt &p1,
         const tripoint_om_omt &p2,
         int dir1, int dir2, int base_z )
 {
 
     const overmap_highway_settings &highway_settings = settings->overmap_highway;
     // base-level segment OMT to use until finalize_highways()
     const oter_type_str_id &reserved_terrain_id = highway_settings.reserved_terrain_id;
     // upper-level segment OMT to use until finalize_highways()
     const oter_type_str_id &reserved_terrain_water_id = highway_settings.reserved_terrain_water_id;
     const int HIGHWAY_MAX_DEVIANCE = highway_settings.HIGHWAY_MAX_DEVIANCE;
     const overmap_special_id &fallback_onramp = highway_settings.fallback_onramp;
 
     Highway_path highway_path;
     om_direction::type direction1 = om_direction::all[dir1];
     om_direction::type direction2 = om_direction::all[dir2];
     cata_assert( direction1 != direction2 );
     //reverse directions for drawing
     direction1 = om_direction::opposite( direction1 );
     direction2 = om_direction::opposite( direction2 );
     bool parallel = om_direction::are_parallel( direction1, direction2 );
     bool north_south = direction1 == om_direction::type::north ||
                        direction1 == om_direction::type::south;
 
-    //if either point is invalid, fallback to onramp for valid points only
     bool p1_invalid = p1.is_invalid();
     bool p2_invalid = p2.is_invalid();
     if( !p1_invalid ) {
         if( !point_outside_overmap_corner( p1, HIGHWAY_MAX_DEVIANCE ) ) {
             debugmsg( "highway path start point outside of expected deviance" );
         }
     }
     if( !p2_invalid ) {
         if( !point_outside_overmap_corner( p2, HIGHWAY_MAX_DEVIANCE ) ) {
             debugmsg( "highway path end point outside of expected deviance" );
         }
     }
 
-    if( p1_invalid || p2_invalid ) {
-        if( !p1_invalid ) {
-            tripoint_om_omt p1_rotated = p1;
-            highway_segment_offset( p1_rotated, direction1 );
-            place_special_forced( fallback_onramp, p1_rotated, direction1 );
-        }
-        if( !p2_invalid ) {
-            tripoint_om_omt p2_rotated = p2;
-            highway_segment_offset( p2_rotated, direction2 );
-            place_special_forced( fallback_onramp, p2_rotated, direction2 );
+    //bools are separate from points for falling back to onramps even for valid points
+    auto handle_invalid_points = [this, &fallback_onramp, &p1, &p2, &direction1, &direction2](
+    const bool p1_invalid, const bool p2_invalid ) {
+        if( p1_invalid || p2_invalid ) {
+            if( !p1_invalid ) {
+                tripoint_om_omt p1_rotated = p1;
+                highway_segment_offset( p1_rotated, direction1 );
+                place_special_forced( fallback_onramp, p1_rotated, direction1 );
+            }
+            if( !p2_invalid ) {
+                tripoint_om_omt p2_rotated = p2;
+                highway_segment_offset( p2_rotated, direction2 );
+                place_special_forced( fallback_onramp, p2_rotated, direction2 );
+            }
+            add_msg_debug( debugmode::DF_HIGHWAY,
+                           "overmap (%s) took invalid points and is falling back to onramp.",
+                           loc.to_string_writable() );
+            return true;
         }
-        add_msg_debug( debugmode::DF_HIGHWAY,
-                       "overmap (%s) took invalid points and is falling back to onramp.",
-                       loc.to_string_writable() );
+        return false;
+    };
+
+    //if either point is invalid, fallback to onramp for valid points only
+    if( handle_invalid_points( p1_invalid, p2_invalid ) ) {
         return highway_path;
     }
 
     add_msg_debug( debugmode::DF_HIGHWAY, "overmap (%s) attempting to draw bend from %s to %s.",
                    loc.to_string_writable(), p1.to_string_writable(), p2.to_string_writable() );
 
     std::vector<std::pair<tripoint_om_omt, om_direction::type>> bend_points;
     bool bend_draw_mode = !( p1.x() == p2.x() || p1.y() == p2.y() );
 
     //determine bends; z-values are not accounted for here
     if( bend_draw_mode ) {
         //we need to draw two bends
         if( parallel ) {
             bool two_bends = false;
+            const tripoint_rel_omt diff = tripoint_rel_omt( p1 - p2 ).abs();
             if( north_south ) { // N/S
-                two_bends |= ( abs( p1.x() - p2.x() ) > HIGHWAY_MAX_DEVIANCE );
+                two_bends |= diff.x() >= HIGHWAY_MAX_DEVIANCE;
             } else { // E/W
-                two_bends |= ( abs( p1.y() - p2.y() ) > HIGHWAY_MAX_DEVIANCE );
+                two_bends |= diff.y() >= HIGHWAY_MAX_DEVIANCE;
             }
             if( two_bends ) {
+                //invalid two-bend configuration
+                if( diff.x() < HIGHWAY_MAX_DEVIANCE || diff.y() < HIGHWAY_MAX_DEVIANCE ) {
+                    handle_invalid_points( true, true );
+                    return highway_path;
+                }
                 tripoint_om_omt bend_midpoint = midpoint( p1, p2 );
                 bend_points.emplace_back( closest_corner_in_direction( p1, bend_midpoint, direction1 ) );
                 bend_points.emplace_back( closest_corner_in_direction( bend_midpoint, p2,
                                           bend_points.back().second ) );
             } else {
                 bend_draw_mode = false;
             }
         } else { //we need to draw exactly one bend (p1->p2)
             bend_points.emplace_back( closest_corner_in_direction( p1, p2, direction1 ) );
         }
     }
 
     //the z-value of any tripoints is an indicator for whether the returned highway path is above water
     //but all reserved highway OMTs are placed at z=0
     //the current direction the highway path is traveling (also as vector)
     if( bend_draw_mode ) {
         place_highway_lines_with_bends( highway_path, bend_points, p1, p2, direction1, base_z );
     } else {
         //quick path for no bends
         Highway_path straight_line = place_highway_line( p1, p2, direction1, base_z );
         for( const intrahighway_node &p : straight_line ) {
             highway_path.emplace_back( p );
         }
     }
 
     highway_handle_special_z( highway_path, base_z );
 
     //place reserved terrain and specials on path
     for( const intrahighway_node &node : highway_path ) {
         pf::directed_node<tripoint_om_omt> node_z0( tripoint_om_omt(


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return point_rel_omt( bend_offset_base.x() * current_direction.x() - bend_length_vector.x(),
                          bend_offset_base.y() * current_direction.y() - bend_length_vector.y() );
}

tripoint_om_omt overmap::find_highway_intersection_point( const overmap_special_id &special,
        const tripoint_om_omt &center, const om_direction::type &dir, int border ) const
{

    if( !special_on_water( this, special, center, dir ) ) {
        return center;
    }

```


## base: e169946:mission_ui.cpp

commit e169946c4fd3a51053830c8ccb9051382f7d3b42 (2024-04-23): Keyboard tab navigation (courtesy of mqrause)
file: src/mission_ui.cpp

### The change
```
diff --git a/src/mission_ui.cpp b/src/mission_ui.cpp
index b52f233077..69ce9d1470 100644
--- a/src/mission_ui.cpp
+++ b/src/mission_ui.cpp
@@ -1,137 +1,189 @@
 #include "game.h" // IWYU pragma: associated
 
 #include <algorithm>
 #include <map>
 #include <string>
 #include <vector>
 
 #include "avatar.h"
 #include "calendar.h"
 #include "color.h"
 #include "debug.h"
 #include "input_context.h"
 #include "mission.h"
 #include "npc.h"
 #include "output.h"
 #include "string_formatter.h"
 #include "translations.h"
 #include "ui.h"
 #include "ui_manager.h"
 #include "cata_imgui.h"
 #include "imgui/imgui.h"
 
+enum class mission_ui_tab_enum : int {
+    ACTIVE = 0,
+    COMPLETED,
+    FAILED,
+    num_tabs
+};
+
+static mission_ui_tab_enum &operator++( mission_ui_tab_enum &c )
+{
+    c = static_cast<mission_ui_tab_enum>( static_cast<int>( c ) + 1 );
+    if( c == mission_ui_tab_enum::num_tabs ) {
+        c = static_cast<mission_ui_tab_enum>( 0 );
+    }
+    return c;
+}
+
+static mission_ui_tab_enum &operator--( mission_ui_tab_enum &c )
+{
+    if( c == static_cast<mission_ui_tab_enum>( 0 ) ) {
+        c = mission_ui_tab_enum::num_tabs;
+    }
+    c = static_cast<mission_ui_tab_enum>( static_cast<int>( c ) - 1 );
+    return c;
+}
+
 class mission_ui;
 
 class mission_ui
 {
         friend class mission_ui_impl;
     public:
         void draw_mission_ui();
 };
 
 class mission_ui_impl : public cataimgui::window
 {
         mission_ui &parent;
     public:
         std::string last_action;
         explicit mission_ui_impl( mission_ui &parent ) : cataimgui::window( _( "Your missions" ),
                     ImGuiWindowFlags_NoMove | ImGuiWindowFlags_NoNav ),
             parent( parent ) {
         }
 
     private:
         void draw_mission_names( std::vector<mission *> missions, int &selected_mission );
         void draw_selected_description( std::vector<mission *> missions, int &selected_mission );
 
+        mission_ui_tab_enum selected_tab = mission_ui_tab_enum::ACTIVE;
+        mission_ui_tab_enum switch_tab = mission_ui_tab_enum::num_tabs;
+
     protected:
         void draw_controls() override;
 };
 
 void mission_ui::draw_mission_ui()
 {
     input_context ctxt;
     mission_ui_impl p_impl( *this );
 
     ctxt.register_navigate_ui_list();
     ctxt.register_leftright();
     ctxt.register_action( "NEXT_TAB" );
     ctxt.register_action( "PREV_TAB" );
     ctxt.register_action( "SELECT" );
     ctxt.register_action( "MOUSE_MOVE" );
     ctxt.register_action( "HELP_KEYBINDINGS" );
     ctxt.register_action( "QUIT" );
+    // Smooths out our handling, makes tabs load immediately after input instead of waiting for next.
+    ctxt.set_timeout( 10 );
 
     while( true ) {
         ui_manager::redraw_invalidated();
 
 
         p_impl.last_action = ctxt.handle_input();
 
         if( p_impl.last_action == "QUIT" ) {
             break;
         }
     }
 }
 
 void mission_ui_impl::draw_controls()
 {
     std::vector<mission *> umissions;
 
     static int selected_mission = 0;
 
     if( last_action == "QUIT" ) {
         return;
     } else if( last_action == "UP" ) {
         ImGui::SetKeyboardFocusHere( -1 );
         selected_mission--;
     } else if( last_action == "DOWN" ) {
         ImGui::SetKeyboardFocusHere( 1 );
         selected_mission++;
     } else if( last_action == "NEXT_TAB" || last_action == "RIGHT" ) {
         selected_mission = 0;
-        //tab++
+        switch_tab = selected_tab;
+        ++switch_tab;
     } else if( last_action == "PREV_TAB" || last_action == "LEFT" ) {
         selected_mission = 0;
-        //switch_tab--;
+        switch_tab = selected_tab;
+        --switch_tab;
     }
 
+    ImGuiTabItemFlags_ flags = ImGuiTabItemFlags_None;
+
     if( ImGui::BeginTabBar( "##TAB_BAR" ) ) {
-        if( ImGui::BeginTabItem( _( "ACTIVE" ) ) ) {
+        flags = ImGuiTabItemFlags_None;
+        if( switch_tab == mission_ui_tab_enum::ACTIVE ) {
+            flags = ImGuiTabItemFlags_SetSelected;
+            switch_tab = mission_ui_tab_enum::num_tabs;
+        }
+        if( ImGui::BeginTabItem( _( "ACTIVE" ), nullptr, flags ) ) {
+            selected_tab = mission_ui_tab_enum::ACTIVE;
             umissions = get_avatar().get_active_missions();
             ImGui::EndTabItem();
         }
-        if( ImGui::BeginTabItem( _( "COMPLETED" ) ) ) {
+        flags = ImGuiTabItemFlags_None;
+        if( switch_tab == mission_ui_tab_enum::COMPLETED ) {
+            flags = ImGuiTabItemFlags_SetSelected;
+            switch_tab = mission_ui_tab_enum::num_tabs;
+        }
+        if( ImGui::BeginTabItem( _( "COMPLETED" ), nullptr, flags ) ) {
+            selected_tab = mission_ui_tab_enum::COMPLETED;
             umissions = get_avatar().get_completed_missions();
             ImGui::EndTabItem();
         }
-        if( ImGui::BeginTabItem( _( "FAILED" ) ) ) {
+        flags = ImGuiTabItemFlags_None;
+        if( switch_tab == mission_ui_tab_enum::FAILED ) {
+            flags = ImGuiTabItemFlags_SetSelected;
+            switch_tab = mission_ui_tab_enum::num_tabs;
+        }
+        if( ImGui::BeginTabItem( _( "FAILED" ), nullptr, flags ) ) {
+            selected_tab = mission_ui_tab_enum::FAILED;
             umissions = get_avatar().get_failed_missions();
             ImGui::EndTabItem();
         }
         ImGui::Separator();
         ImGui::EndTabBar();
     }
 
     if( selected_mission < 0 ) {
         selected_mission = 0;
     }
 
     if( selected_mission > umissions.size() - 1 ) {
         selected_mission = umissions.size() - 1;
     }
 
     if( umissions.empty() ) {
         ImGui::Text( _( "No missions!" ) );
         return;
     }
 
     // All window sizes are currently static values until I've finished building the thing.
     if( ImGui::BeginTable( "##MISSION_TABLE", 2, ImGuiTableFlags_None, ImVec2( 900.0f, 500.f ) ) ) {
         ImGui::TableSetupColumn( _( "Missions" ), ImGuiTableColumnFlags_WidthFixed, 300.0f );
         ImGui::TableSetupColumn( _( "Description" ), ImGuiTableColumnFlags_WidthFixed, 600.0f );
         ImGui::TableHeadersRow();
         ImGui::TableNextColumn();
         draw_mission_names( umissions, selected_mission );
         ImGui::TableNextColumn();
         draw_selected_description( umissions, selected_mission );
         ImGui::EndTable();


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        void draw_selected_description( std::vector<mission *> missions, int &selected_mission );

        mission_ui_tab_enum selected_tab = mission_ui_tab_enum::ACTIVE;
        mission_ui_tab_enum switch_tab = mission_ui_tab_enum::num_tabs;

    protected:
        void draw_controls() override;
};

void mission_ui::draw_mission_ui()
{
    input_context ctxt;
    mission_ui_impl p_impl( *this );

    ctxt.register_navigate_ui_list();
    ctxt.register_leftright();
    ctxt.register_action( "NEXT_TAB" );
    ctxt.register_action( "PREV_TAB" );
    ctxt.register_action( "SELECT" );
    ctxt.register_action( "MOUSE_MOVE" );
    ctxt.register_action( "HELP_KEYBINDINGS" );
    ctxt.register_action( "QUIT" );
    // Smooths out our handling, makes tabs load immediately after input instead of waiting for next.
    ctxt.set_timeout( 10 );

    while( true ) {
        ui_manager::redraw_invalidated();


        p_impl.last_action = ctxt.handle_input();

        if( p_impl.last_action == "QUIT" ) {
            break;
        }
    }

    mission_ui_impl p_impl( *this );

    ctxt.register_navigate_ui_list();
    ctxt.register_leftright();
    ctxt.register_action( "NEXT_TAB" );
    ctxt.register_action( "PREV_TAB" );
    ctxt.register_action( "SELECT" );
    ctxt.register_action( "MOUSE_MOVE" );
    ctxt.register_action( "HELP_KEYBINDINGS" );
    ctxt.register_action( "QUIT" );
    // Smooths out our handling, makes tabs load immediately after input instead of waiting for next.
    ctxt.set_timeout( 10 );

    while( true ) {
        ui_manager::redraw_invalidated();


        p_impl.last_action = ctxt.handle_input();

        if( p_impl.last_action == "QUIT" ) {
            break;
        }
    }

```


## base: f5c5346:creature.cpp

commit f5c53464db0e2f9c3ddfc2c8ba4b1507a7c47071 (2025-01-17): ranged attack can_dodge check
file: src/creature.cpp

### The change
```
diff --git a/src/creature.cpp b/src/creature.cpp
index 842456a8f6..17256d65fc 100644
--- a/src/creature.cpp
+++ b/src/creature.cpp
@@ -1267,129 +1267,133 @@ void Creature::print_proj_avoid_msg( Creature *source, viewer &player_view ) con
  * @param source Pointer to the creature who shot the projectile.
  * @param attack A structure describing the attack and its results.
  * @param print_messages enables message printing by default.
  */
 void Creature::deal_projectile_attack( Creature *source, dealt_projectile_attack &attack,
                                        const double &missed_by, bool print_messages,
                                        const weakpoint_attack &wp_attack )
 {
     const bool magic = attack.proj.proj_effects.count( ammo_effect_MAGIC ) > 0;
     if( missed_by >= 1.0 && !magic ) {
         // Total miss
         return;
     }
     // If carrying a rider, there is a chance the hits may hit rider instead.
     if( has_effect( effect_ridden ) ) {
         monster *mons = as_monster();
         if( mons && mons->mounted_player ) {
             if( !mons->has_flag( mon_flag_MECH_DEFENSIVE ) &&
                 one_in( std::max( 2, mons->get_size() - mons->mounted_player->get_size() ) ) ) {
                 mons->mounted_player->deal_projectile_attack( source, attack, missed_by, print_messages,
                                                               wp_attack );
                 return;
             }
         }
     }
     const projectile &proj = attack.proj;
     dealt_damage_instance &dealt_dam = attack.dealt_dam;
     const auto &proj_effects = proj.proj_effects;
 
     viewer &player_view = get_player_view();
-
-    const double goodhit = accuracy_projectile_attack( attack.proj.speed, missed_by );
-    // We only trigger a dodge attempt if it's a relatively slow projectile.
-    if( attack.proj.speed < 20 ) {
-        on_try_dodge(); // There's a dodge roll in accuracy_projectile_attack()
-    }
-
     Character *guy = as_character();
     if( guy ) {
         double range_dodge_chance = guy->enchantment_cache->modify_value( enchant_vals::mod::RANGE_DODGE,
                                     1.0f ) - 1.0f;
         if( x_in_y( range_dodge_chance, 1.0f ) ) {
             on_try_dodge();
             print_proj_avoid_msg( source, player_view );
             return;
         }
     }
 
-    if( goodhit >= 1.0 && !magic ) {
+    const bool can_dodge = !magic && attack.proj.speed < 20 &&
+                           ( !guy || guy->can_try_dodge().success() );
+    double goodhit = can_dodge ?
+                     accuracy_projectile_attack( attack.proj.speed, missed_by ) :
+                     missed_by;
+    // We only trigger a dodge attempt if it's a relatively slow projectile.
+    if( can_dodge ) {
+        on_try_dodge(); // There's a dodge roll in accuracy_projectile_attack()
+    }
+
+    if( goodhit >= 1.0 ) {
         if( !print_messages ) {
             return;
         }
         print_proj_avoid_msg( source, player_view );
         return;
     }
 
     // Create a copy that records whether the attack is a crit.
     weakpoint_attack wp_attack_copy = wp_attack;
     wp_attack_copy.type = weakpoint_attack::attack_type::PROJECTILE;
     wp_attack_copy.source = attack.shrapnel ? nullptr : source;
     wp_attack_copy.target = this;
     wp_attack_copy.accuracy = goodhit;
     wp_attack_copy.compute_wp_skill();
 
     projectile_attack_results hit_selection = select_body_part_projectile_attack( proj, goodhit,
             magic, missed_by, wp_attack_copy );
     wp_attack_copy.is_crit = hit_selection.is_crit;
 
     // copy it, since we're mutating.
-    damage_instance impact = proj.impact;
+    // use shot_impact after point-blank
+    damage_instance impact = proj.multishot ? proj.shot_impact : proj.impact;
     if( hit_selection.damage_mult > 0.0f && proj_effects.count( ammo_effect_NO_DAMAGE_SCALING ) ) {
         hit_selection.damage_mult = 1.0f;
     }
 
     impact.mult_damage( hit_selection.damage_mult );
 
     if( proj_effects.count( ammo_effect_NOGIB ) > 0 ) {
         float dmg_ratio = static_cast<float>( impact.total_damage() ) / get_hp_max( hit_selection.bp_hit );
         if( dmg_ratio > 1.25f ) {
             impact.mult_damage( 1.0f / dmg_ratio );
         }
     }
 
     dealt_dam = deal_damage( source, hit_selection.bp_hit, impact, wp_attack_copy, *hit_selection.wp );
     // Force damage instance to match the selected body point
     dealt_dam.bp_hit = hit_selection.bp_hit;
     // Retrieve the selected weakpoint from the damage instance.
     hit_selection.wp_hit = dealt_dam.wp_hit;
 
     proj.apply_effects_damage( *this, source, dealt_dam, goodhit < accuracy_critical );
 
     int total_dam = dealt_dam.total_damage();
 
     if( print_messages ) {
         messaging_projectile_attack( source, hit_selection, total_dam );
     }
 
     check_dead_state();
-    attack.hit_critter = this;
+    attack.last_hit_critter = this;
     attack.missed_by = goodhit;
     attack.headshot = hit_selection.is_headshot;
     attack.targets_hit[this].first++;
     if( total_dam > 0 ) {
         attack.targets_hit[this].second += total_dam;
     }
 }
 
 dealt_damage_instance Creature::deal_damage( Creature *source, bodypart_id bp,
         const damage_instance &dam, const weakpoint_attack &attack, const weakpoint &wp )
 {
     if( is_dead_state() || has_flag( json_flag_CANNOT_TAKE_DAMAGE ) ) {
         return dealt_damage_instance();
     }
     int total_damage = 0;
     int total_base_damage = 0;
     int total_pain = 0;
     damage_instance d = dam; // copy, since we will mutate in absorb_hit
 
     dealt_damage_instance dealt_dams;
     weakpoint_attack attack_copy = attack;
     if( attack.accuracy == -1.0 ) {
         attack_copy.source = source;
         attack_copy.target = this;
         attack_copy.compute_wp_skill();
     }
     const weakpoint *wkpt = absorb_hit( attack_copy, bp, d, wp );
     dealt_dams.wp_hit = wkpt == nullptr ? "" : wkpt->get_name();
 
     // Add up all the damage units dealt

```


## base: f1262af:item_tname.cpp

commit f1262af8a4a5227b2908462404e4bf7d9626527d (2024-03-01): [BombasticPerks] A new playstyle perk: Enchanting Master (#71702)
file: src/item_tname.cpp

### The change
```
diff --git a/src/item_tname.cpp b/src/item_tname.cpp
index e4332cf8af..3dcc8db546 100644
--- a/src/item_tname.cpp
+++ b/src/item_tname.cpp
@@ -92,60 +92,80 @@ std::string durability( item const &it, unsigned int /* quantity */,
         ( it.damage() != 0 || ( it.degradation() > 0 && it.degradation() >= it.max_damage() / 5 ) ||
           ( show_bars && it.is_armor() ) ) ) {
         return it.durability_indicator();
     }
     return {};
 }
 
 std::string wheel_diameter( item const &it, unsigned int /* quantity */,
                             segment_bitset const &/* segments */ )
 {
     if( it.is_wheel() && it.type->wheel->diameter > 0 ) {
         return string_format( pgettext( "vehicle adjective", "%d\" " ), it.type->wheel->diameter );
     }
     return {};
 }
 
 std::string burn( item const &it, unsigned int /* quantity */,
                   segment_bitset const &/* segments */ )
 {
     if( !it.made_of_from_type( phase_id::LIQUID ) ) {
         if( it.volume() >= 1_liter && it.burnt * 125_ml >= it.volume() ) {
             return pgettext( "burnt adjective", "badly burnt " );
         }
         if( it.burnt > 0 ) {
             return pgettext( "burnt adjective", "burnt " );
         }
     }
     return {};
 }
 
+std::string custom_item_prefix( item const &it, unsigned int /* quantity */,
+                                segment_bitset const &/* segments */ )
+{
+    std::string prefix;
+    for( const flag_id &f : it.get_prefix_flags() ) {
+        prefix += f->item_prefix().translated();
+    }
+    return prefix;
+}
+
+std::string custom_item_suffix( item const &it, unsigned int /* quantity */,
+                                segment_bitset const &/* segments */ )
+{
+    std::string suffix;
+    for( const flag_id &f : it.get_suffix_flags() ) {
+        suffix.insert( 0, f->item_suffix().translated() );
+    }
+    return suffix;
+}
+
 std::string label( item const &it, unsigned int quantity, segment_bitset const &segments )
 {
     if( !it.is_craft() ) {
         return it.label( quantity, segments[tname::segments::VARIANT],
                          ( segments & tname::tname_conditional ) == tname::tname_conditional,
                          segments[tname::segments::CORPSE] );
     }
     return {};
 }
 
 std::string mods( item const &it, unsigned int /* quantity */,
                   segment_bitset const &/* segments */ )
 {
     int amt = 0;
     if( it.is_armor() && it.has_clothing_mod() ) {
         amt++;
     }
     if( ( ( it.is_gun() || it.is_tool() || it.is_magazine() ) && !it.is_power_armor() ) ||
         it.get_contents().has_additional_pockets() ) {
 
         for( const item *mod : it.is_gun() ? it.gunmods() : it.toolmods() ) {
             if( !it.type->gun || !it.type->gun->built_in_mods.count( mod->typeId() ) ||
                 !it.type->gun->default_mods.count( mod->typeId() ) ) {
                 amt++;
             }
         }
         amt += it.get_contents().get_added_pockets().size();
     }
     if( amt > 0 ) {
         return string_format( "+%d", amt );
@@ -515,62 +535,64 @@ std::string relic_charges( item const &it, unsigned int /* quantity */,
         return string_format( " (%d/%d)", it.relic_data->charges(), it.relic_data->max_charges() );
     }
     return {};
 }
 
 std::string category( item const &it, unsigned int quantity,
                       segment_bitset const &segments )
 {
     nc_color const &color = segments[tname::segments::FOOD_PERISHABLE] && it.is_food()
                             ? it.color_in_inventory( &get_avatar() )
                             : c_magenta;
     return colorize( it.get_category_of_contents().name_noun( quantity ), color );
 }
 
 // function type that prints an element of tname::segments
 using decl_f_print_segment = std::string( item const &it, unsigned int quantity,
                              segment_bitset const &segments );
 constexpr size_t num_segments = static_cast<size_t>( tname::segments::last_segment );
 
 constexpr std::array<decl_f_print_segment *, num_segments> get_segs_array()
 {
     std::array<decl_f_print_segment *, num_segments> arr{};
     arr[static_cast<size_t>( tname::segments::FAULTS ) ] = faults;
     arr[static_cast<size_t>( tname::segments::DIRT ) ] = dirt_symbol;
     arr[static_cast<size_t>( tname::segments::OVERHEAT ) ] = overheat_symbol;
     arr[static_cast<size_t>( tname::segments::FAVORITE_PRE ) ] = pre_asterisk;
     arr[static_cast<size_t>( tname::segments::DURABILITY ) ] = durability;
     arr[static_cast<size_t>( tname::segments::WHEEL_DIAMETER ) ] = wheel_diameter;
     arr[static_cast<size_t>( tname::segments::BURN ) ] = burn;
     arr[static_cast<size_t>( tname::segments::WEAPON_MODS ) ] = weapon_mods;
+    arr[static_cast<size_t>( tname::segments::CUSTOM_ITEM_PREFIX )] = custom_item_prefix;
     arr[static_cast<size_t>( tname::segments::TYPE ) ] = label;
     arr[static_cast<size_t>( tname::segments::CATEGORY ) ] = category;
+    arr[static_cast<size_t>( tname::segments::CUSTOM_ITEM_SUFFIX )] = custom_item_suffix;
     arr[static_cast<size_t>( tname::segments::MODS ) ] = mods;
     arr[static_cast<size_t>( tname::segments::CRAFT ) ] = craft;
     arr[static_cast<size_t>( tname::segments::WHITEBLACKLIST ) ] = wbl_mark;
     arr[static_cast<size_t>( tname::segments::CHARGES ) ] = noop;
     arr[static_cast<size_t>( tname::segments::FOOD_TRAITS ) ] = food_traits;
     arr[static_cast<size_t>( tname::segments::FOOD_STATUS ) ] = food_status;
     arr[static_cast<size_t>( tname::segments::FOOD_IRRADIATED ) ] = food_irradiated;
     arr[static_cast<size_t>( tname::segments::TEMPERATURE ) ] = temperature;
     arr[static_cast<size_t>( tname::segments::LOCATION_HINT ) ] = location_hint;
     arr[static_cast<size_t>( tname::segments::CLOTHING_SIZE ) ] = clothing_size;
     arr[static_cast<size_t>( tname::segments::ETHEREAL ) ] = ethereal;
     arr[static_cast<size_t>( tname::segments::FILTHY ) ] = filthy;
     arr[static_cast<size_t>( tname::segments::BROKEN ) ] = segment_broken;
     arr[static_cast<size_t>( tname::segments::CBM_STATUS ) ] = cbm_status;
     arr[static_cast<size_t>( tname::segments::UPS ) ] = ups;
     arr[static_cast<size_t>( tname::segments::TAGS ) ] = tags;
     arr[static_cast<size_t>( tname::segments::VARS ) ] = vars;
     arr[static_cast<size_t>( tname::segments::WETNESS ) ] = wetness;
     arr[static_cast<size_t>( tname::segments::ACTIVE ) ] = active;
     arr[static_cast<size_t>( tname::segments::SEALED ) ] = sealed;
     arr[static_cast<size_t>( tname::segments::FAVORITE_POST ) ] = post_asterisk;
     arr[static_cast<size_t>( tname::segments::RELIC ) ] = relic_charges;
     arr[static_cast<size_t>( tname::segments::LINK ) ] = noop;
     arr[static_cast<size_t>( tname::segments::TECHNIQUES ) ] = noop;
     arr[static_cast<size_t>( tname::segments::CONTENTS ) ] = contents;
 
     return arr;
 }
 constexpr bool all_segments_have_printers()
 {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

std::string custom_item_prefix( item const &it, unsigned int /* quantity */,
                                segment_bitset const &/* segments */ )
{
    std::string prefix;
    for( const flag_id &f : it.get_prefix_flags() ) {
        prefix += f->item_prefix().translated();
    }
    return prefix;
}

std::string custom_item_suffix( item const &it, unsigned int /* quantity */,
                                segment_bitset const &/* segments */ )
{
    std::string suffix;
    for( const flag_id &f : it.get_suffix_flags() ) {
        suffix.insert( 0, f->item_suffix().translated() );
    }
    return suffix;
}

    return colorize( it.get_category_of_contents().name_noun( quantity ), color );
}

// function type that prints an element of tname::segments
using decl_f_print_segment = std::string( item const &it, unsigned int quantity,
                             segment_bitset const &segments );
constexpr size_t num_segments = static_cast<size_t>( tname::segments::last_segment );

constexpr std::array<decl_f_print_segment *, num_segments> get_segs_array()
{
    std::array<decl_f_print_segment *, num_segments> arr{};
    arr[static_cast<size_t>( tname::segments::FAULTS ) ] = faults;
    arr[static_cast<size_t>( tname::segments::DIRT ) ] = dirt_symbol;
    arr[static_cast<size_t>( tname::segments::OVERHEAT ) ] = overheat_symbol;
    arr[static_cast<size_t>( tname::segments::FAVORITE_PRE ) ] = pre_asterisk;
    arr[static_cast<size_t>( tname::segments::DURABILITY ) ] = durability;
    arr[static_cast<size_t>( tname::segments::WHEEL_DIAMETER ) ] = wheel_diameter;
    arr[static_cast<size_t>( tname::segments::BURN ) ] = burn;
    arr[static_cast<size_t>( tname::segments::WEAPON_MODS ) ] = weapon_mods;
    arr[static_cast<size_t>( tname::segments::CUSTOM_ITEM_PREFIX )] = custom_item_prefix;
    arr[static_cast<size_t>( tname::segments::TYPE ) ] = label;
    arr[static_cast<size_t>( tname::segments::CATEGORY ) ] = category;
    arr[static_cast<size_t>( tname::segments::CUSTOM_ITEM_SUFFIX )] = custom_item_suffix;
    arr[static_cast<size_t>( tname::segments::MODS ) ] = mods;
    arr[static_cast<size_t>( tname::segments::CRAFT ) ] = craft;
    arr[static_cast<size_t>( tname::segments::WHITEBLACKLIST ) ] = wbl_mark;
    arr[static_cast<size_t>( tname::segments::CHARGES ) ] = noop;
    arr[static_cast<size_t>( tname::segments::FOOD_TRAITS ) ] = food_traits;
    arr[static_cast<size_t>( tname::segments::FOOD_STATUS ) ] = food_status;
    arr[static_cast<size_t>( tname::segments::FOOD_IRRADIATED ) ] = food_irradiated;
    arr[static_cast<size_t>( tname::segments::TEMPERATURE ) ] = temperature;
    arr[static_cast<size_t>( tname::segments::LOCATION_HINT ) ] = location_hint;
    arr[static_cast<size_t>( tname::segments::CLOTHING_SIZE ) ] = clothing_size;
    arr[static_cast<size_t>( tname::segments::ETHEREAL ) ] = ethereal;
    arr[static_cast<size_t>( tname::segments::FILTHY ) ] = filthy;
    arr[static_cast<size_t>( tname::segments::BROKEN ) ] = segment_broken;
    arr[static_cast<size_t>( tname::segments::CBM_STATUS ) ] = cbm_status;
    arr[static_cast<size_t>( tname::segments::UPS ) ] = ups;
    arr[static_cast<size_t>( tname::segments::TAGS ) ] = tags;
    arr[static_cast<size_t>( tname::segments::VARS ) ] = vars;
    arr[static_cast<size_t>( tname::segments::WETNESS ) ] = wetness;
    arr[static_cast<size_t>( tname::segments::ACTIVE ) ] = active;
    arr[static_cast<size_t>( tname::segments::SEALED ) ] = sealed;
    arr[static_cast<size_t>( tname::segments::FAVORITE_POST ) ] = post_asterisk;
    arr[static_cast<size_t>( tname::segments::RELIC ) ] = relic_charges;
    arr[static_cast<size_t>( tname::segments::LINK ) ] = noop;
    arr[static_cast<size_t>( tname::segments::TECHNIQUES ) ] = noop;
    arr[static_cast<size_t>( tname::segments::CONTENTS ) ] = contents;

    return arr;
}
constexpr bool all_segments_have_printers()
{
    for( decl_f_print_segment *printer : get_segs_array() ) {
        if( printer == nullptr ) {
            return false;
        }
    }

```


## base: a7611ef:scent_map.cpp

commit a7611ef04132b4cea5705f77e7d72e743961fc16 (2020-09-18): scent_move() optimizations (#44142)
file: src/scent_map.cpp

### The change
```
diff --git a/src/scent_map.cpp b/src/scent_map.cpp
index f92ab9bc30..52759bc542 100644
--- a/src/scent_map.cpp
+++ b/src/scent_map.cpp
@@ -92,60 +92,65 @@ void scent_map::shift( const point &sm_shift )
     grscent = new_scent;
 }
 
 int scent_map::get( const tripoint &p ) const
 {
     if( inbounds( p ) && grscent[p.x][p.y] > 0 ) {
         return get_unsafe( p );
     }
     return 0;
 }
 
 void scent_map::set( const tripoint &p, int value, const scenttype_id &type )
 {
     if( inbounds( p ) ) {
         set_unsafe( p, value, type );
     }
 }
 
 void scent_map::set_unsafe( const tripoint &p, int value, const scenttype_id &type )
 {
     grscent[p.x][p.y] = value;
     if( !type.is_empty() ) {
         typescent = type;
     }
 }
 int scent_map::get_unsafe( const tripoint &p ) const
 {
     return grscent[p.x][p.y] - std::abs( get_map().get_abs_sub().z - p.z );
 }
 
+scenttype_id scent_map::get_type() const
+{
+    return typescent;
+}
+
 scenttype_id scent_map::get_type( const tripoint &p ) const
 {
     scenttype_id id;
     if( inbounds( p ) && grscent[p.x][p.y] > 0 ) {
         id = typescent;
     }
     return id;
 }
 
 bool scent_map::inbounds( const tripoint &p ) const
 {
     // HACK: This weird long check here is a hack around the fact that scentmap is 2D
     // A z-level can access scentmap if it is within SCENT_MAP_Z_REACH flying z-level move from player's z-level
     // That is, if a flying critter could move directly up or down (or stand still) and be on same z-level as player
     const int levz = get_map().get_abs_sub().z;
     const bool scent_map_z_level_inbounds = ( p.z == levz ) ||
                                             ( std::abs( p.z - levz ) == SCENT_MAP_Z_REACH &&
                                                     get_map().valid_move( p, tripoint( p.xy(), levz ), false, true ) );
     if( !scent_map_z_level_inbounds ) {
         return false;
     }
     return inbounds( p.xy() );
 }
 
 bool scent_map::inbounds( const point &p ) const
 {
     static constexpr point scent_map_boundary_min{};
     static constexpr point scent_map_boundary_max( MAPSIZE_X, MAPSIZE_Y );
 
     static constexpr half_open_rectangle<point> scent_map_boundaries(


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        return get_unsafe( p );
    }
    return 0;
}

void scent_map::set( const tripoint &p, int value, const scenttype_id &type )
{
    if( inbounds( p ) ) {
        set_unsafe( p, value, type );
    }
}

void scent_map::set_unsafe( const tripoint &p, int value, const scenttype_id &type )
{
    grscent[p.x][p.y] = value;
    if( !type.is_empty() ) {
        typescent = type;
    }
}
int scent_map::get_unsafe( const tripoint &p ) const
{
    return grscent[p.x][p.y] - std::abs( get_map().get_abs_sub().z - p.z );
}

scenttype_id scent_map::get_type() const
{
    return typescent;
}

scenttype_id scent_map::get_type( const tripoint &p ) const
{
    scenttype_id id;
    if( inbounds( p ) && grscent[p.x][p.y] > 0 ) {
        id = typescent;
    }
    return id;
}

bool scent_map::inbounds( const tripoint &p ) const
{
    // HACK: This weird long check here is a hack around the fact that scentmap is 2D
    // A z-level can access scentmap if it is within SCENT_MAP_Z_REACH flying z-level move from player's z-level
    // That is, if a flying critter could move directly up or down (or stand still) and be on same z-level as player
    const int levz = get_map().get_abs_sub().z;
    const bool scent_map_z_level_inbounds = ( p.z == levz ) ||
                                            ( std::abs( p.z - levz ) == SCENT_MAP_Z_REACH &&
                                                    get_map().valid_move( p, tripoint( p.xy(), levz ), false, true ) );
    if( !scent_map_z_level_inbounds ) {
        return false;
    }
    return inbounds( p.xy() );
}

bool scent_map::inbounds( const point &p ) const
{
    static constexpr point scent_map_boundary_min{};
    static constexpr point scent_map_boundary_max( MAPSIZE_X, MAPSIZE_Y );

    static constexpr half_open_rectangle<point> scent_map_boundaries(
        scent_map_boundary_min, scent_map_boundary_max );

    return scent_map_boundaries.contains( p );
}

void scent_map::update( const tripoint &center, map &m )
{
    // Stop updating scent after X turns of the player not moving.
    // Once wind is added, need to reset this on wind shifts as well.
    if( !player_last_position || center != *player_last_position ) {
        player_last_position.emplace( center );
        player_last_moved = calendar::turn;
    } else if( player_last_moved + 1000_turns < calendar::turn ) {
        return;
    }

    // note: the next four intermediate matrices need to be at least
    // [2*SCENT_RADIUS+3][2*SCENT_RADIUS+1] in size to hold enough data
    // The code I'm modifying used [MAPSIZE_X]. I'm staying with that to avoid new bugs.

    // These two matrices are transposed so that x addresses are contiguous in memory
    scent_array<int> sum_3_scent_y;
    scent_array<int> squares_used_y;

    // these are for caching flag lookups
    scent_array<bool> blocks_scent; // currently only TFLAG_NO_SCENT blocks scent
    scent_array<bool> reduces_scent;

    // for loop constants
    const int scentmap_minx = center.x - SCENT_RADIUS;
    const int scentmap_maxx = center.x + SCENT_RADIUS;
    const int scentmap_miny = center.y - SCENT_RADIUS;
    const int scentmap_maxy = center.y + SCENT_RADIUS;

    // decrease this to reduce gas spread. Keep it under 125 for
    // stability. This is essentially a decimal number * 1000.
    const int diffusivity = 100;

    // The new scent flag searching function. Should be wayyy faster than the old one.
    m.scent_blockers( blocks_scent, reduces_scent, point( scentmap_minx - 1, scentmap_miny - 1 ),
                      point( scentmap_maxx + 1, scentmap_maxy + 1 ) );
    // Sum neighbors in the y direction.  This way, each square gets called 3 times instead of 9
    // times. This cost us an extra loop here, but it also eliminated a loop at the end, so there
    // is a net performance improvement over the old code. Could probably still be better.
    // note: this method needs an array that is one square larger on each side in the x direction
    // than the final scent matrix. I think this is fine since SCENT_RADIUS is less than
    // MAPSIZE_X, but if that changes, this may need tweaking.
    for( int x = scentmap_minx - 1; x <= scentmap_maxx + 1; ++x ) {
        for( int y = scentmap_miny; y <= scentmap_maxy; ++y ) {
            // remember the sum of the scent val for the 3 neighboring squares that can defuse into
            sum_3_scent_y[y][x] = 0;
            squares_used_y[y][x] = 0;
            for( int i = y - 1; i <= y + 1; ++i ) {
                if( !blocks_scent[x][i] ) {
                    if( reduces_scent[x][i] ) {
                        // only 20% of scent can diffuse on REDUCE_SCENT squares
                        sum_3_scent_y[y][x] += 2 * grscent[x][i];
                        squares_used_y[y][x] += 2;
                    } else {
                        sum_3_scent_y[y][x] += 10 * grscent[x][i];
                        squares_used_y[y][x] += 10;
                    }
                }
            }
        }

```


## base: a4bcd31:veh_interact.cpp

commit a4bcd31ce02a34aab4c15d87b097644f45607c19 (2013-07-23): Use look_around() to choose headlight facing direction instead of a menu.
file: veh_interact.cpp

### The change
```
diff --git a/veh_interact.cpp b/veh_interact.cpp
index c53e1779fa..d50e414a57 100644
--- a/veh_interact.cpp
+++ b/veh_interact.cpp
@@ -919,90 +919,87 @@ void complete_vehicle (game *g)
         debugmsg ("Activity ACT_VEHICLE: vehicle not found");
         return;
     }
     char cmd = (char) g->u.activity.index;
     int dx = g->u.activity.values[4];
     int dy = g->u.activity.values[5];
     int part = g->u.activity.values[6];
     int type = g->u.activity.values[7];
     std::vector<component> tools;
     int welder_charges = ((it_tool *) g->itypes["welder"])->charges_per_use;
     itype_id itm;
     int partnum;
     item used_item;
     bool broken;
     int replaced_wheel;
     std::vector<int> parts;
     int dd = 2;
     switch (cmd)
     {
     case 'i':
         partnum = veh->install_part (dx, dy, (vpart_id) part);
         if(partnum < 0)
             debugmsg ("complete_vehicle install part fails dx=%d dy=%d id=%d", dx, dy, part);
         used_item = consume_vpart_item (g, (vpart_id) part);
         veh->get_part_properties_from_item(g, partnum, used_item); //transfer damage, etc.
         tools.push_back(component("welder", welder_charges));
         tools.push_back(component("toolset", welder_charges/20));
         g->consume_tools(&g->u, tools, true);
 
         if ( part == vp_head_light ) {
-            int choice = menu(true, "Choose facing direction:", "N", "NW", "W", "SW", "S", "SE", "E", "NE", NULL);
-            int dir;
-            switch(choice) {
-                    case 1:
-                        dir = 0;
-                        break;
-                    case 2:
-                        dir = 45;
-                        break;
-                    case 3:
-                        dir = 90;
-                        break;
-                    case 4:
-                        dir = 135;
-                        break;
-                    case 5:
-                        dir = 180;
-                        break;
-                    case 6:
-                        dir = 225;
-                        break;
-                    case 7:
-                        dir = 270;
-                        break;
-                    case 8:
-                        dir = 315;
-                        break;
-                    default:
-                        dir = 0;
-                        break;
+            // Need map-relative coordinates to compare to output of look_around.
+            int gx, gy;
+            veh->coord_translate(dx, dy, gx, gy);
+            // Stash offset and set it to the location of the part so look_around will start there.
+            int px = g->u.view_offset_x;
+            int py = g->u.view_offset_y;
+            g->u.view_offset_x = gx;
+            g->u.view_offset_y = gy;
+            popup("Chose a facing direction for the new headlight.");
+            point headlight_target = g->look_around();
+            // Restore previous view offsets.
+            g->u.view_offset_x = px;
+            g->u.view_offset_y = py;
+            // TODO: set this in degrees instead of cardinals and sub-cardinals.
+            direction headlight_facing = direction_from( veh->global_x() + gx, veh->global_y() + gy,
+                                                         headlight_target.x, headlight_target.y );
+            int dir = 0;
+            switch( headlight_facing ) {
+            case NORTH:     dir = 0;   break;
+            case NORTHWEST: dir = 45;  break;
+            case WEST:      dir = 90;  break;
+            case SOUTHWEST: dir = 135; break;
+            case SOUTH:     dir = 180; break;
+            case SOUTHEAST: dir = 225; break;
+            case EAST:      dir = 270; break;
+            case NORTHEAST: dir = 315; break;
+            default:        dir = 0;   break;
             }
 
             veh->parts[partnum].direction = dir;
         }
 
         g->add_msg ("You install a %s into the %s.",
                     vpart_list[part].name, veh->name.c_str());
         g->u.practice (g->turn, "mechanics", vpart_list[part].difficulty * 5 + 20);
         break;
     case 'r':
         if (veh->parts[part].hp <= 0)
         {
             used_item = consume_vpart_item (g, veh->parts[part].id);
             tools.push_back(component("wrench", -1));
             g->consume_tools(&g->u, tools, true);
             tools.clear();
             dd = 0;
             veh->insides_dirty = true;
         }
         tools.push_back(component("welder", welder_charges));
         tools.push_back(component("toolset", welder_charges/20));
         g->consume_tools(&g->u, tools, true);
         veh->parts[part].hp = veh->part_info(part).durability;
         g->add_msg ("You repair the %s's %s.",
                     veh->name.c_str(), veh->part_info(part).name);
         g->u.practice (g->turn, "mechanics", (vpart_list[part].difficulty + dd) * 5 + 20);
         break;
     case 'f':
         if (!g->pl_refill_vehicle(*veh, part, true))
             debugmsg ("complete_vehicle refill broken");


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void complete_vehicle (game *g)
{
    if (g->u.activity.values.size() < 7)
    {
        debugmsg ("Invalid activity ACT_VEHICLE values:%d", g->u.activity.values.size());
        return;
    }
    vehicle *veh = g->m.veh_at (g->u.activity.values[0], g->u.activity.values[1]);
    if (!veh)
    {
        debugmsg ("Activity ACT_VEHICLE: vehicle not found");
        return;
    }
    char cmd = (char) g->u.activity.index;
    int dx = g->u.activity.values[4];
    int dy = g->u.activity.values[5];
    int part = g->u.activity.values[6];
    int type = g->u.activity.values[7];
    std::vector<component> tools;
    int welder_charges = ((it_tool *) g->itypes["welder"])->charges_per_use;
    itype_id itm;
    int partnum;
    item used_item;
    bool broken;
    int replaced_wheel;
    std::vector<int> parts;
    int dd = 2;
    switch (cmd)
    {
    case 'i':
        partnum = veh->install_part (dx, dy, (vpart_id) part);
        if(partnum < 0)
            debugmsg ("complete_vehicle install part fails dx=%d dy=%d id=%d", dx, dy, part);
        used_item = consume_vpart_item (g, (vpart_id) part);
        veh->get_part_properties_from_item(g, partnum, used_item); //transfer damage, etc.
        tools.push_back(component("welder", welder_charges));
        tools.push_back(component("toolset", welder_charges/20));
        g->consume_tools(&g->u, tools, true);

        if ( part == vp_head_light ) {
            // Need map-relative coordinates to compare to output of look_around.
            int gx, gy;
            veh->coord_translate(dx, dy, gx, gy);
            // Stash offset and set it to the location of the part so look_around will start there.
            int px = g->u.view_offset_x;
            int py = g->u.view_offset_y;
            g->u.view_offset_x = gx;
            g->u.view_offset_y = gy;
            popup("Chose a facing direction for the new headlight.");
            point headlight_target = g->look_around();
            // Restore previous view offsets.
            g->u.view_offset_x = px;
            g->u.view_offset_y = py;
            // TODO: set this in degrees instead of cardinals and sub-cardinals.
            direction headlight_facing = direction_from( veh->global_x() + gx, veh->global_y() + gy,
                                                         headlight_target.x, headlight_target.y );
            int dir = 0;
            switch( headlight_facing ) {
            case NORTH:     dir = 0;   break;
            case NORTHWEST: dir = 45;  break;
            case WEST:      dir = 90;  break;
            case SOUTHWEST: dir = 135; break;
            case SOUTH:     dir = 180; break;
            case SOUTHEAST: dir = 225; break;
            case EAST:      dir = 270; break;
            case NORTHEAST: dir = 315; break;
            default:        dir = 0;   break;
            }

            veh->parts[partnum].direction = dir;
        }

        g->add_msg ("You install a %s into the %s.",
                    vpart_list[part].name, veh->name.c_str());
        g->u.practice (g->turn, "mechanics", vpart_list[part].difficulty * 5 + 20);
        break;
    case 'r':
        if (veh->parts[part].hp <= 0)
        {
            used_item = consume_vpart_item (g, veh->parts[part].id);
            tools.push_back(component("wrench", -1));
            g->consume_tools(&g->u, tools, true);
            tools.clear();
            dd = 0;
            veh->insides_dirty = true;
        }
        tools.push_back(component("welder", welder_charges));
        tools.push_back(component("toolset", welder_charges/20));
        g->consume_tools(&g->u, tools, true);
        veh->parts[part].hp = veh->part_info(part).durability;
        g->add_msg ("You repair the %s's %s.",
                    veh->name.c_str(), veh->part_info(part).name);
        g->u.practice (g->turn, "mechanics", (vpart_list[part].difficulty + dd) * 5 + 20);
        break;
    case 'f':
        if (!g->pl_refill_vehicle(*veh, part, true))
            debugmsg ("complete_vehicle refill broken");
        g->pl_refill_vehicle(*veh, part);
        break;
    case 'o':
        // Dump contents of part at player's feet, if any.
        for (int i = 0; i < veh->parts[part].items.size(); i++)
            g->m.add_item_or_charges (g->u.posx, g->u.posy, veh->parts[part].items[i], 1, false);
        veh->parts[part].items.clear();

        broken = veh->parts[part].hp <= 0;
        if (!broken) {
            used_item = veh->item_from_part( part );
            g->m.add_item(g->u.posx, g->u.posy, used_item);
            if(type!=SEL_JACK) // Changing tires won't make you a car mechanic
                g->u.practice (g->turn, "mechanics", 2 * 5 + 20);
        }
        if (veh->parts.size() < 2)
        {
            g->add_msg ("You completely dismantle %s.", veh->name.c_str());
            g->u.activity.type = ACT_NULL;
            g->m.destroy_vehicle (veh);
        }
        else
        {
            g->add_msg ("You remove %s%s from %s.", broken? "broken " : "",
                        veh->part_info(part).name, veh->name.c_str());
            veh->remove_part (part);
        }
        break;
    case 's':
        g->u.siphon_gas(g, veh);
        break;
    case 'c':
        parts = veh->parts_at_relative( dx, dy );
        if( parts.size() ) {
            item removed_wheel;
            replaced_wheel = veh->part_with_feature( parts[0], vpf_wheel, false );
            broken = veh->parts[replaced_wheel].hp <= 0;
            if( replaced_wheel != -1 ) {
                removed_wheel = veh->item_from_part( replaced_wheel );
                veh->remove_part( replaced_wheel );
                g->add_msg( "You replace one of the %s's tires with %s.",
                            veh->name.c_str(), vpart_list[part].name );
            } else {
                debugmsg( "no wheel to remove when changing wheels." );
                return;
            }
            partnum = veh->install_part( dx, dy, (vpart_id) part );
            if( partnum < 0 )
                debugmsg ("complete_vehicle tire change fails dx=%d dy=%d id=%d", dx, dy, part);
            used_item = consume_vpart_item( g, (vpart_id) part );
            veh->get_part_properties_from_item( g, partnum, used_item ); //transfer damage, etc.
            // Place the removed wheel on the map last so consume_vpart_item() doesn't pick it.
            if ( !broken ) {
                g->m.add_item( g->u.posx, g->u.posy, removed_wheel );
            }
        }

        break;
    default:;
    }
}

```


## base: c88d0cd:veh_type.cpp

commit c88d0cd7882bd5869e5151e5e443919e71e075d7 (2025-08-24): vpart_info easy optional/mandatory conversion
file: src/veh_type.cpp

### The change
```
diff --git a/src/veh_type.cpp b/src/veh_type.cpp
index 30b0f8e8b9..d88a639645 100644
--- a/src/veh_type.cpp
+++ b/src/veh_type.cpp
@@ -22,60 +22,62 @@
 #include "debug.h"
 #include "enums.h"
 #include "flag.h"
 #include "flat_set.h"
 #include "flexbuffer_json.h"
 #include "game_constants.h"
 #include "generic_factory.h"
 #include "item.h"
 #include "item_factory.h"
 #include "item_group.h"
 #include "item_pocket.h"
 #include "itype.h"
 #include "json.h"
 #include "magic_enchantment.h"
 #include "map.h"
 #include "output.h"
 #include "pocket_type.h"
 #include "requirements.h"
 #include "ret_val.h"
 #include "string_formatter.h"
 #include "translations.h"
 #include "units.h"
 #include "units_utility.h"
 #include "value_ptr.h"
 #include "vehicle.h"
 #include "vehicle_group.h"
 #include "vpart_position.h"
 #include "vpart_range.h"
 #include "wcwidth.h"
 
+class emit;
+
 namespace
 {
 generic_factory<vehicle_prototype> vehicle_prototype_factory( "vehicle", "id" );
 generic_factory<vpart_info> vpart_info_factory( "vehicle_part", "id" );
 } // namespace
 
 static const ammotype ammo_battery( "battery" );
 
 static const itype_id fuel_type_animal( "animal" );
 
 static const quality_id qual_JACK( "JACK" );
 static const quality_id qual_LIFT( "LIFT" );
 
 static const quality_id qual_PISTOL( "PISTOL" );
 static const quality_id qual_SMG( "SMG" );
 
 static const skill_id skill_launcher( "launcher" );
 
 static const vpart_id vpart_turret_generic( "turret_generic" );
 
 // GENERAL GUIDELINES
 // To determine mount position for parts (dx, dy), check this scheme:
 //         orthogonal dir left: (Y-)
 //                ^
 //  back: X-   -------> forward dir: X+
 //                v
 //         orthogonal dir right (Y+)
 //
 // i.e, if you want to add a part to the back from the center of vehicle,
 // use dx = -1, dy = 0;
@@ -246,162 +248,156 @@ void vehicles::parts::load( const JsonObject &jo, const std::string &src )
 }
 
 void vpart_info::handle_inheritance( const vpart_info &copy_from,
                                      const std::unordered_map<std::string, vpart_info> &abstracts )
 {
     *this = copy_from; // use assignment operator, like the normal copy-from handling is done
 
     // vehicle parts have special treatment; the following chunk tries to massage copy-from into
     // looks_like: follows copy-from chain to find the first real part id and sets it as looks_like,
     // or sets it to the last abstract, makes up to 5 jumps.
     looks_like = copy_from.id.str();
     for( int i = 0; i < 5; i++ ) {
         if( vpart_info_factory.is_valid( vpart_id( looks_like ) ) ) {
             break; // real part
         }
         const auto abstract_it = abstracts.find( looks_like );
         if( abstract_it == abstracts.end() ) {
             break; // looks_like might invalid vpart id (but valid furniture/terrain etc tile)
         }
         if( abstract_it->second.looks_like.empty() ) {
             break; // abstract has no looks_like
         }
         looks_like = abstract_it->second.looks_like;
     }
 }
 
 void vpart_info::load( const JsonObject &jo, const std::string &src )
 {
     const bool strict = src == "dda";
 
-    assign( jo, "name", name_, strict );
-    assign( jo, "item", base_item, strict );
-    assign( jo, "remove_as", removed_item, strict );
-    assign( jo, "location", location, strict );
-    assign( jo, "durability", durability, strict );
-    assign( jo, "damage_modifier", dmg_mod, strict );
-    assign( jo, "energy_consumption", energy_consumption, strict );
-    assign( jo, "power", power, strict );
-    assign( jo, "epower", epower, strict );
-    assign( jo, "emissions", emissions, strict );
-    assign( jo, "exhaust", exhaust, strict );
-    assign( jo, "fuel_type", fuel_type, strict );
-    assign( jo, "default_ammo", default_ammo, strict );
-    assign( jo, "folded_volume", folded_volume, strict );
-    optional( jo, was_loaded, "size", size );
-    assign( jo, "bonus", bonus, strict );
-    assign( jo, "cargo_weight_modifier", cargo_weight_modifier, strict );
-    assign( jo, "categories", categories, strict );
-    assign( jo, "flags", flags, strict );
-    assign( jo, "description", description, strict );
-    optional( jo, was_loaded, "color", color, nc_color_reader{} );
-    optional( jo, was_loaded, "broken_color", color_broken, nc_color_reader{} );
-    assign( jo, "comfort", comfort, strict );
+    optional( jo, was_loaded, "name", name_ );
+    optional( jo, was_loaded, "item", base_item );
+    optional( jo, was_loaded, "remove_as", removed_item );
+    optional( jo, was_loaded, "location", location );
+    optional( jo, was_loaded, "durability", durability, 0 );
+    optional( jo, was_loaded, "damage_modifier", dmg_mod, 100 );
+    optional( jo, was_loaded, "energy_consumption", energy_consumption, 0_W );
+    optional( jo, was_loaded, "power", power, 0_W );
+    optional( jo, was_loaded, "epower", epower, 0_W );
+    optional( jo, was_loaded, "emissions", emissions, string_id_reader<emit> {} );
+    optional( jo, was_loaded, "exhaust", exhaust, string_id_reader<emit> {} );
+    optional( jo, was_loaded, "fuel_type", fuel_type, itype_id::NULL_ID() );
+    optional( jo, was_loaded, "default_ammo", default_ammo, itype_id::NULL_ID() );
+    optional( jo, was_loaded, "folded_volume", folded_volume, std::nullopt );
+    optional( jo, was_loaded, "size", size, 0_ml );
+    optional( jo, was_loaded, "bonus", bonus, 0 );
+    optional( jo, was_loaded, "cargo_weight_modifier", cargo_weight_modifier, 100 );
+    optional( jo, was_loaded, "categories", categories, string_reader{} );
+    optional( jo, was_loaded, "flags", flags, string_reader{} );
+    optional( jo, was_loaded, "description", description );
+    optional( jo, was_loaded, "color", color, nc_color_reader{}, c_light_gray );
+    optional( jo, was_loaded, "broken_color", color_broken, nc_color_reader{}, c_light_gray );
+    optional( jo, was_loaded, "comfort", comfort, 0 );
     int legacy_floor_bedding_warmth = units::to_legacy_bodypart_temp_delta( floor_bedding_warmth );
     assign( jo, "floor_bedding_warmth", legacy_floor_bedding_warmth, strict );
     floor_bedding_warmth = units::from_legacy_bodypart_temp_delta( legacy_floor_bedding_warmth );
     int legacy_bonus_fire_warmth_feet = units::to_legacy_bodypart_temp_delta( bonus_fire_warmth_feet );
     assign( jo, "bonus_fire_warmth_feet", legacy_bonus_fire_warmth_feet, strict );
     bonus_fire_warmth_feet = units::from_legacy_bodypart_temp_delta( legacy_bonus_fire_warmth_feet );
 
     int enchant_num = 0;
     for( JsonValue jv : jo.get_array( "enchantments" ) ) {
         std::string enchant_name = "INLINE_ENCH_" + name_ + "_" + std::to_string( enchant_num++ );
         enchantments.push_back( enchantment::load_inline_enchantment( jv, src, enchant_name ) );
     }
 
     if( jo.has_array( "variants" ) ) {
         variants.clear();
         for( const JsonObject jo_variant : jo.get_array( "variants" ) ) {
             vpart_variant v;
             v.load( jo_variant, true );
             if( variant_default.empty() ) {
                 variant_default = v.id;
             }
             variants[v.id] = v;
         }
     }
 
     if( jo.has_array( "variants_bases" ) ) {
         variants_bases.clear();
         for( const JsonObject jo : jo.get_array( "variants_bases" ) ) {
             variants_bases.emplace_back( jo.get_string( "id" ), jo.get_string( "label" ) );
         }
     }
 
     if( jo.has_member( "requirements" ) ) {
         JsonObject reqs = jo.get_object( "requirements" );
 
         parse_vp_reqs( reqs, id, "install", install_reqs, install_skills, install_moves );
         parse_vp_reqs( reqs, id, "removal", removal_reqs, removal_skills, removal_moves );
         parse_vp_reqs( reqs, id, "repair",  repair_reqs,  repair_skills, repair_moves );
     }
 
     if( jo.has_member( "control_requirements" ) ) {
         JsonObject reqs = jo.get_object( "control_requirements" );
 
         parse_vp_control_reqs( reqs, id, "air", control_air );
         parse_vp_control_reqs( reqs, id, "land", control_land );
     }
 
-    assign( jo, "looks_like", looks_like, strict );
+    optional( jo, was_loaded, "looks_like", looks_like, looks_like );
 
     if( jo.has_member( "breaks_into" ) ) {
         breaks_into_group = item_group::load_item_group(
                                 jo.get_member( "breaks_into" ), "collection", "breaks_into for vpart " + id.str() );
     }
 
-    JsonArray qual = jo.get_array( "qualities" );
-    if( !qual.empty() ) {
-        qualities.clear();
-        for( JsonArray pair : qual ) {
-            qualities[ quality_id( pair.get_string( 0 ) ) ] = pair.get_int( 1 );
-        }
-    }
+    optional( jo, was_loaded, "qualities", qualities, weighted_string_id_reader<quality_id, int> {std::nullopt} );
 
     JsonArray tools = jo.get_array( "pseudo_tools" );
     if( !tools.empty() ) {
         pseudo_tools.clear();
         while( tools.has_more() ) {
             const JsonObject tooldef = tools.next_object();
             const itype_id tool_id( tooldef.get_string( "id" ) );
             const std::string hotkey_str = tooldef.has_string( "hotkey" ) ? tooldef.get_string( "hotkey" ) : "";
             const int hotkey = hotkey_str.empty() ? -1 : static_cast<int>( hotkey_str[0] );
             if( !pseudo_tools.insert( { tool_id, hotkey } ).second ) {
                 debugmsg( "Insert failed on %s to %s's tools, duplicate?", tool_id.str(), id.str() );
             }
         }
     }
-    assign( jo, "folding_tools", folding_tools, strict );
-    assign( jo, "unfolding_tools", unfolding_tools, strict );
-    assign( jo, "folding_time", folding_time, strict );
-    assign( jo, "unfolding_time", unfolding_time, strict );
+    optional( jo, was_loaded, "folding_tools", folding_tools, string_id_reader<itype> {} );
+    optional( jo, was_loaded, "unfolding_tools", unfolding_tools, string_id_reader<itype> {} );
+    optional( jo, was_loaded, "folding_time", folding_time, 10_seconds );
+    optional( jo, was_loaded, "unfolding_time", unfolding_time, 10_seconds );
 
     if( jo.has_member( "damage_reduction" ) ) {
         JsonObject dred = jo.get_object( "damage_reduction" );
         damage_reduction = load_damage_map( dred );
     }
 
     if( has_flag( "ENGINE" ) ) {
         if( !engine_info ) {
             engine_info.emplace();
         }
         assign( jo, "backfire_threshold", engine_info->backfire_threshold, strict );
         assign( jo, "backfire_freq", engine_info->backfire_freq, strict );
         assign( jo, "noise_factor", engine_info->noise_factor, strict );
         assign( jo, "damaged_power_factor", engine_info->damaged_power_factor, strict );
         assign( jo, "m2c", engine_info->m2c, strict );
         assign( jo, "muscle_power_factor", engine_info->muscle_power_factor, strict );
         assign( jo, "exclusions", engine_info->exclusions, strict );
         assign( jo, "fuel_options", engine_info->fuel_opts, strict );
     }
 
     if( has_flag( "WHEEL" ) ) {
         if( !wheel_info ) {
             wheel_info.emplace();
         }
 
         assign( jo, "rolling_resistance", wheel_info->rolling_resistance, strict );
         assign( jo, "contact_area", wheel_info->contact_area, strict );
         assign( jo, "wheel_offroad_rating", wheel_info->offroad_rating, strict );
         if( const std::optional<JsonValue> jo_termod = jo.get_member_opt( "wheel_terrain_modifiers" ) ) {
             wheel_info->terrain_modifiers.clear();

```


## base: 94e14e8:debug_menu.cpp

commit 94e14e829d178ae2ceb6db4ac0ae6685f75c55b7 (2024-11-07): Unrevert#77339
file: src/debug_menu.cpp

### The change
```
diff --git a/src/debug_menu.cpp b/src/debug_menu.cpp
index 93848dbf2a..895a9d6564 100644
--- a/src/debug_menu.cpp
+++ b/src/debug_menu.cpp
@@ -155,61 +155,60 @@ static const trait_id trait_DEBUG_BIONICS( "DEBUG_BIONICS" );
 static const trait_id trait_DEBUG_CLAIRVOYANCE( "DEBUG_CLAIRVOYANCE" );
 static const trait_id trait_DEBUG_CLOAK( "DEBUG_CLOAK" );
 static const trait_id trait_DEBUG_HS( "DEBUG_HS" );
 static const trait_id trait_DEBUG_LIGHT( "DEBUG_LIGHT" );
 static const trait_id trait_DEBUG_LS( "DEBUG_LS" );
 static const trait_id trait_DEBUG_MANA( "DEBUG_MANA" );
 static const trait_id trait_DEBUG_MIND_CONTROL( "DEBUG_MIND_CONTROL" );
 static const trait_id trait_DEBUG_NODMG( "DEBUG_NODMG" );
 static const trait_id trait_DEBUG_NOTEMP( "DEBUG_NOTEMP" );
 static const trait_id trait_DEBUG_SPEED( "DEBUG_SPEED" );
 static const trait_id trait_DEBUG_STAMINA( "DEBUG_STAMINA" );
 static const trait_id trait_NONE( "NONE" );
 
 #if defined(TILES)
 #include "sdl_wrappers.h"
 #endif
 
 #define dbg(x) DebugLog((x),D_GAME) << __FILE__ << ":" << __LINE__ << ": "
 
 namespace io
 {
 
 template<>
 std::string enum_to_string<debug_menu::debug_menu_index>( debug_menu::debug_menu_index v )
 {
     switch( v ) {
         // *INDENT-OFF*
         case debug_menu::debug_menu_index::WISH: return "WISH";
         case debug_menu::debug_menu_index::SHORT_TELEPORT: return "SHORT_TELEPORT";
         case debug_menu::debug_menu_index::LONG_TELEPORT: return "LONG_TELEPORT";
-        case debug_menu::debug_menu_index::REVEAL_MAP: return "REVEAL_MAP";
         case debug_menu::debug_menu_index::SPAWN_NPC: return "SPAWN_NPC";
         case debug_menu::debug_menu_index::SPAWN_NAMED_NPC: return "SPAWN_NAMED_NPC";
         case debug_menu::debug_menu_index::SPAWN_OM_NPC: return "SPAWN_OM_NPC";
         case debug_menu::debug_menu_index::SPAWN_MON: return "SPAWN_MON";
         case debug_menu::debug_menu_index::GAME_STATE: return "GAME_STATE";
         case debug_menu::debug_menu_index::KILL_AREA: return "KILL_AREA";
         case debug_menu::debug_menu_index::KILL_NPCS: return "KILL_NPCS";
         case debug_menu::debug_menu_index::MUTATE: return "MUTATE";
         case debug_menu::debug_menu_index::SPAWN_VEHICLE: return "SPAWN_VEHICLE";
         case debug_menu::debug_menu_index::CHANGE_SKILLS: return "CHANGE_SKILLS";
         case debug_menu::debug_menu_index::CHANGE_THEORY: return "CHANGE_THEORY";
         case debug_menu::debug_menu_index::LEARN_MA: return "LEARN_MA";
         case debug_menu::debug_menu_index::UNLOCK_RECIPES: return "UNLOCK_RECIPES";
         case debug_menu::debug_menu_index::FORGET_ALL_RECIPES: return "FORGET_ALL_RECIPES";
         case debug_menu::debug_menu_index::FORGET_ALL_ITEMS: return "FORGET_ALL_ITEMS";
         case debug_menu::debug_menu_index::EDIT_PLAYER: return "EDIT_PLAYER";
         case debug_menu::debug_menu_index::EDIT_MONSTER: return "EDIT_MONSTER";
         case debug_menu::debug_menu_index::CONTROL_NPC: return "CONTROL_NPC";
         case debug_menu::debug_menu_index::SPAWN_ARTIFACT: return "SPAWN_ARTIFACT";
         case debug_menu::debug_menu_index::SPAWN_CLAIRVOYANCE: return "SPAWN_CLAIRVOYANCE";
         case debug_menu::debug_menu_index::SPAWN_HORDE: return "SPAWN_HORDE";
         case debug_menu::debug_menu_index::MAP_EDITOR: return "MAP_EDITOR";
         case debug_menu::debug_menu_index::CHANGE_WEATHER: return "CHANGE_WEATHER";
         case debug_menu::debug_menu_index::WIND_DIRECTION: return "WIND_DIRECTION";
         case debug_menu::debug_menu_index::WIND_SPEED: return "WIND_SPEED";
         case debug_menu::debug_menu_index::GEN_SOUND: return "GEN_SOUND";
         case debug_menu::debug_menu_index::KILL_MONS: return "KILL_MONS";
         case debug_menu::debug_menu_index::DISPLAY_HORDES: return "DISPLAY_HORDES";
         case debug_menu::debug_menu_index::TEST_IT_GROUP: return "TEST_IT_GROUP";
         case debug_menu::debug_menu_index::DAMAGE_SELF: return "DAMAGE_SELF";
@@ -433,84 +432,87 @@ class mission_debug
         static void edit_mission( mission &m );
         static void edit( Character &who );
         static void edit_player();
         static void edit_npc( npc &who );
         static std::string describe( const mission &m );
 };
 
 // Used for quick setup
 static std::vector<trait_id> setup_traits{trait_DEBUG_BIONICS, trait_DEBUG_CLAIRVOYANCE, trait_DEBUG_CLOAK,
            trait_DEBUG_HS, trait_DEBUG_LIGHT, trait_DEBUG_LS, trait_DEBUG_MANA, trait_DEBUG_MIND_CONTROL,
            trait_DEBUG_NODMG, trait_DEBUG_NOTEMP, trait_DEBUG_STAMINA, trait_DEBUG_SPEED};
 
 static std::string first_word( const std::string &str )
 {
     const size_t space_pos = str.find( ' ' );
     if( space_pos == std::string::npos || space_pos == 0 ) {
         return str;
     }
     return str.substr( 0, space_pos );
 }
 
 bool is_debug_character()
 {
     static const std::unordered_set<std::string> debug_names = {
         "Debug", "Test", "Sandbox", "Staging", "QA", "UAT"
     };
     return debug_names.count( first_word( get_player_character().name ) ) ||
            debug_names.count( first_word( world_generator->active_world->world_name ) );
 }
 
-static void prompt_or_do_map_reveal( int reveal_level = 0 )
+void prompt_map_reveal( const std::optional<tripoint_abs_omt> &p )
 {
-    if( reveal_level == 0 ) {
-        uilist vis_sel;
-        vis_sel.text = _( "Reveal at which vision level?" );
-        for( int i = static_cast<int>( om_vision_level::unseen );
-             i < static_cast<int>( om_vision_level::last ); ++i ) {
-            vis_sel.addentry( i, true, std::nullopt, io::enum_to_string( static_cast<om_vision_level>( i ) ) );
-        }
-        vis_sel.query();
-        reveal_level = vis_sel.ret;
-        if( reveal_level == UILIST_CANCEL ) {
-            return;
-        }
+    uilist vis_sel;
+    vis_sel.text = _( "Reveal at which vision level?" );
+    for( int i = static_cast<int>( om_vision_level::full );
+         i >= static_cast<int>( om_vision_level::unseen ); --i ) {
+        vis_sel.addentry( i, true, std::nullopt, io::enum_to_string( static_cast<om_vision_level>( i ) ) );
+    }
+    vis_sel.query();
+    if( vis_sel.ret == UILIST_CANCEL ) {
+        return;
     }
-    overmap &cur_om = g->get_cur_om();
+    map_reveal( vis_sel.ret, p );
+}
+
+void map_reveal( int reveal_level_int, const std::optional<tripoint_abs_omt> &p )
+{
+    const om_vision_level reveal_level = static_cast<om_vision_level>( reveal_level_int );
+    overmap &om = !p ? g->get_cur_om() : overmap_buffer.get( project_to<coords::om>( *p ).xy() );
     for( int i = 0; i < OMAPX; i++ ) {
         for( int j = 0; j < OMAPY; j++ ) {
             for( int k = -OVERMAP_DEPTH; k <= OVERMAP_HEIGHT; k++ ) {
-                cur_om.set_seen( { i, j, k }, static_cast<om_vision_level>( reveal_level ), true );
+                om.set_seen( { i, j, k }, reveal_level, true );
             }
         }
     }
-    add_msg( m_good, _( "Current overmap revealed." ) );
+    add_msg( m_good, !p ? _( "Current overmap revealed." ) : _( "Overmap revealed." ) );
 }
 
 static int player_uilist()
 {
     std::vector<uilist_entry> uilist_initializer = {
         { uilist_entry( debug_menu_index::MUTATE, true, 'M', _( "Mutate" ) ) },
         { uilist_entry( debug_menu_index::CHANGE_SKILLS, true, 's', _( "Change all skills" ) ) },
         { uilist_entry( debug_menu_index::CHANGE_THEORY, true, 'T', _( "Change all skills theoretical knowledge" ) ) },
         { uilist_entry( debug_menu_index::LEARN_MA, true, 'l', _( "Learn all melee styles" ) ) },
         { uilist_entry( debug_menu_index::UNLOCK_RECIPES, true, 'r', _( "Unlock all recipes" ) ) },
         { uilist_entry( debug_menu_index::FORGET_ALL_RECIPES, true, 'f', _( "Forget all recipes" ) ) },
         { uilist_entry( debug_menu_index::FORGET_ALL_ITEMS, true, 'F', _( "Forget all items" ) ) },
         { uilist_entry( debug_menu_index::EDIT_PLAYER, true, 'p', _( "Edit player/NPC" ) ) },
         { uilist_entry( debug_menu_index::DAMAGE_SELF, true, 'd', _( "Damage self" ) ) },
         { uilist_entry( debug_menu_index::BLEED_SELF, true, 'b', _( "Bleed self" ) ) },
         { uilist_entry( debug_menu_index::SET_AUTOMOVE, true, 'a', _( "Set auto move route" ) ) },
         { uilist_entry( debug_menu_index::CONTROL_NPC, true, 'x', _( "Control NPC follower" ) ) },
         { uilist_entry( debug_menu_index::IMPORT_FOLLOWER, true, 'i', _( "Import follower" ) ) },
         { uilist_entry( debug_menu_index::EXPORT_FOLLOWER, true, 'e', _( "Export follower" ) ) },
         { uilist_entry( debug_menu_index::EXPORT_SELF, true, 'E', _( "Export self" ) ) },
     };
     if( !spell_type::get_all().empty() ) {
         uilist_initializer.emplace_back( debug_menu_index::CHANGE_SPELLS, true, 'S',
                                          _( "Change spells" ) );
     }
 
     return uilist( _( "Player…" ), uilist_initializer );
 }
 
 static void normalize_body( Character &u )
@@ -943,61 +945,60 @@ static int teleport_uilist()
         { uilist_entry( debug_menu_index::OM_TELEPORT_COORDINATES, true, 'p', _( "Teleport - specific overmap coordinates" ) ) },
     };
 
     const bool teleport_city_enabled = get_option<bool>( "SELECT_STARTING_CITY" );
     uilist_initializer.emplace_back( debug_menu_index::OM_TELEPORT_CITY,
                                      teleport_city_enabled, 'c', _( "Teleport - specific city" ) );
 
     return uilist( _( "Teleport…" ), uilist_initializer );
 }
 
 static int spawning_uilist()
 {
     const std::vector<uilist_entry> uilist_initializer = {
         { uilist_entry( debug_menu_index::WISH, true, 'w', _( "Spawn an item" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_NPC, true, 'n', _( "Spawn NPC" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_NAMED_NPC, true, 'p', _( "Spawn Named NPC" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_OM_NPC, true, 'N', _( "Spawn random NPC on overmap" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_MON, true, 'm', _( "Spawn monster" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_VEHICLE, true, 'v', _( "Spawn a vehicle" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_ARTIFACT, true, 'a', _( "Spawn artifact" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_CLAIRVOYANCE, true, 'c', _( "Spawn clairvoyance artifact" ) ) },
         { uilist_entry( debug_menu_index::SPAWN_HORDE, true, 'H', _( "Spawn a dummy horde twenty submaps(10 OMTs) to the north" ) ) },
     };
 
     return uilist( _( "Spawning…" ), uilist_initializer );
 }
 
 static int map_uilist()
 {
     const std::vector<uilist_entry> uilist_initializer = {
-        { uilist_entry( debug_menu_index::REVEAL_MAP, true, 'r', _( "Reveal map" ) ) },
         { uilist_entry( debug_menu_index::KILL_AREA, true, 'a', _( "Kill in Area" ) ) },
         { uilist_entry( debug_menu_index::KILL_NPCS, true, 'k', _( "Kill NPCs" ) ) },
         { uilist_entry( debug_menu_index::MAP_EDITOR, true, 'M', _( "Map editor" ) ) },
         { uilist_entry( debug_menu_index::CHANGE_WEATHER, true, 'w', _( "Change weather" ) ) },
         { uilist_entry( debug_menu_index::WIND_DIRECTION, true, 'd', _( "Change wind direction" ) ) },
         { uilist_entry( debug_menu_index::WIND_SPEED, true, 's', _( "Change wind speed" ) ) },
         { uilist_entry( debug_menu_index::GEN_SOUND, true, 'S', _( "Generate sound" ) ) },
         { uilist_entry( debug_menu_index::KILL_MONS, true, 'K', _( "Kill all monsters" ) ) },
         { uilist_entry( debug_menu_index::CHANGE_TIME, true, 't', _( "Change time" ) ) },
         { uilist_entry( debug_menu_index::FORCE_TEMP, true, 'T', _( "Force temperature" ) ) },
         { uilist_entry( debug_menu_index::OM_EDITOR, true, 'O', _( "Overmap editor" ) ) },
         { uilist_entry( debug_menu_index::MAP_EXTRA, true, 'm', _( "Spawn map extra" ) ) },
         { uilist_entry( debug_menu_index::NESTED_MAPGEN, true, 'n', _( "Spawn nested mapgen" ) ) },
     };
 
     return uilist( _( "Map…" ), uilist_initializer );
 }
 
 static int quick_setup_uilist()
 {
     const std::vector<uilist_entry> uilist_initializer = {
         { uilist_entry( debug_menu_index::QUICK_SETUP, true, 'Q', _( "Quick setup…" ) ) },
         { uilist_entry( debug_menu_index::TOGGLE_SETUP_MUTATION, true, 't', _( "Toggle debug mutations" ) ) },
         { uilist_entry( debug_menu_index::NORMALIZE_BODY_STAT, true, 'n', _( "Normalize body stats" ) ) },
         { uilist_entry( debug_menu_index::SIX_MILLION_DOLLAR_SURVIVOR, true, 'B', _( "Install ALL bionics" ) ) },
     };
 
     return uilist( _( "Quick setup…" ), uilist_initializer );
 }
 
@@ -3796,124 +3797,119 @@ static void write_global_vars()
         global_variables &globvars = get_globals();
         auto globals = globvars.get_global_values();
         for( const auto &value : globals ) {
             testfile << "|;" << value.first << ";" << value.second << ";" << std::endl;
         }
 
     }, "var_list" );
 
     popup( _( "Var list written to var_list.output" ) );
 }
 
 void do_debug_quick_setup()
 {
     if( !debug_mode ) {
         // Turn on debug mode if not already on, but without any filters enabled (to prevent log spam).
         // Save a few keypresses.
         debug_mode = true;
         debugmode::enabled_filters.clear();
     }
     Character &u = get_avatar();
     normalize_body( u );
     // Specifically only adds mutations instead of toggling them.
     u.set_mutations( setup_traits );
     u.remove_weapon();
     u.clear_worn();
     item backpack( "debug_backpack" );
     u.wear_item( backpack );
     for( const std::pair<const skill_id, SkillLevel> &pair : u.get_all_skills() ) {
         u.set_skill_level( pair.first, 10 );
     }
-    prompt_or_do_map_reveal( static_cast<int>( om_vision_level::full ) );
+    map_reveal( static_cast<int>( om_vision_level::full ) );
 }
 
 void debug()
 {
     bool debug_menu_has_hotkey = hotkey_for_action( ACTION_DEBUG,
                                  /*maximum_modifier_count=*/ -1, false ).has_value();
     std::optional<debug_menu_index> action = debug_menu_uilist( debug_menu_has_hotkey );
 
     // For the "cheaty" options, disable achievements when used
     achievements_tracker &achievements = get_achievements();
     static const std::unordered_set<debug_menu_index> non_cheaty_options = {
         debug_menu_index::SAVE_SCREENSHOT,
         debug_menu_index::GAME_REPORT,
         debug_menu_index::GAME_MIN_ARCHIVE,
         debug_menu_index::ENABLE_ACHIEVEMENTS,
         debug_menu_index::UNLOCK_ALL,
         debug_menu_index::BENCHMARK,
         debug_menu_index::SHOW_MSG,
         debug_menu_index::QUICKLOAD,
         debug_menu_index::QUIT_NOSAVE,
         debug_menu_index::EXPORT_FOLLOWER,
         debug_menu_index::EXPORT_SELF
     };
     const bool should_disable_achievements = action && !is_debug_character() &&
             !non_cheaty_options.count( *action );
     if( should_disable_achievements && achievements.is_enabled() ) {
         static const std::string query(
             translate_marker(
                 "Using this will disable achievements.  Proceed?"
                 "\nThey can be reenabled in the 'game' section of the menu." ) );
         if( query_yn( _( query ) ) ) {
             achievements.set_enabled( false );
         } else {
             action = std::nullopt;
         }
     }
 
     if( !action ) {
         return;
     }
 
     get_event_bus().send<event_type::uses_debug_menu>( *action );
 
     avatar &player_character = get_avatar();
     map &here = get_map();
     switch( *action ) {
         case debug_menu_index::WISH:
             debug_menu::wishitem( &player_character );
             break;
 
         case debug_menu_index::SHORT_TELEPORT:
             debug_menu::teleport_short();
             break;
 
         case debug_menu_index::LONG_TELEPORT:
             debug_menu::teleport_long();
             break;
 
-        case debug_menu_index::REVEAL_MAP: {
-            prompt_or_do_map_reveal();
-        }
-        break;
-
         case debug_menu_index::SPAWN_NPC:
             spawn_npc();
             break;
 
         case debug_menu_index::SPAWN_NAMED_NPC:
             spawn_named_npc();
             break;
 
         case debug_menu_index::SPAWN_OM_NPC: {
             int num_of_npcs = 1;
             if( query_int( num_of_npcs, _( "How many NPCs to try spawning?" ), num_of_npcs ) ) {
                 for( int i = 0; i < num_of_npcs; i++ ) {
                     g->perhaps_add_random_npc( true );
                 }
             }
         }
         break;
 
         case debug_menu_index::SPAWN_HORDE: {
             const tripoint_abs_ms &player_abs_ms = get_player_character().get_location();
             tripoint_abs_sm horde_dest = project_to<coords::sm>( player_abs_ms );
             horde_dest = horde_dest + point{0, -20}; // 20 submaps to the north
             overmap &om = overmap_buffer.get( project_to<coords::om>( player_abs_ms ).xy() );
             om.debug_force_add_group( mongroup( GROUP_DEBUG_EXACTLY_ONE, horde_dest, 1 ) );
         }
         break;
 
         case debug_menu_index::SPAWN_MON:
             debug_menu::wishmonster( std::nullopt );
             break;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void prompt_map_reveal( const std::optional<tripoint_abs_omt> &p )
{
    uilist vis_sel;
    vis_sel.text = _( "Reveal at which vision level?" );
    for( int i = static_cast<int>( om_vision_level::full );
         i >= static_cast<int>( om_vision_level::unseen ); --i ) {
        vis_sel.addentry( i, true, std::nullopt, io::enum_to_string( static_cast<om_vision_level>( i ) ) );
    }
    vis_sel.query();
    if( vis_sel.ret == UILIST_CANCEL ) {
        return;
    }
    map_reveal( vis_sel.ret, p );
}

void map_reveal( int reveal_level_int, const std::optional<tripoint_abs_omt> &p )
{
    const om_vision_level reveal_level = static_cast<om_vision_level>( reveal_level_int );
    overmap &om = !p ? g->get_cur_om() : overmap_buffer.get( project_to<coords::om>( *p ).xy() );
    for( int i = 0; i < OMAPX; i++ ) {
        for( int j = 0; j < OMAPY; j++ ) {
            for( int k = -OVERMAP_DEPTH; k <= OVERMAP_HEIGHT; k++ ) {
                om.set_seen( { i, j, k }, reveal_level, true );
            }
        }
    }
    add_msg( m_good, !p ? _( "Current overmap revealed." ) : _( "Overmap revealed." ) );
}

    item backpack( "debug_backpack" );
    u.wear_item( backpack );
    for( const std::pair<const skill_id, SkillLevel> &pair : u.get_all_skills() ) {
        u.set_skill_level( pair.first, 10 );
    }

```


## base: dab95f7:mongroup.h

commit dab95f7e61614a0189e1eb7cddfb5ead7e8a655d (2021-12-12): Event-based monsters spawns (#53192)
file: src/mongroup.h

### The change
```
diff --git a/src/mongroup.h b/src/mongroup.h
index 36382b072d..17fd405b8d 100644
--- a/src/mongroup.h
+++ b/src/mongroup.h
@@ -1,129 +1,137 @@
 #pragma once
 #ifndef CATA_SRC_MONGROUP_H
 #define CATA_SRC_MONGROUP_H
 
 #include <iosfwd>
 #include <map>
 #include <set>
 #include <vector>
 
 #include "calendar.h"
 #include "coordinates.h"
+#include "enums.h"
 #include "io_tags.h"
 #include "mapgen.h"
 #include "monster.h"
 #include "point.h"
 #include "type_id.h"
 
 class JsonObject;
 class JsonOut;
 // from overmap.h
 class overmap;
 struct MonsterGroupEntry;
 
 using FreqDef = std::vector<MonsterGroupEntry>;
 using FreqDef_iter = FreqDef::iterator;
 
 struct MonsterGroupEntry {
     mtype_id name;
     mongroup_id group;
     int frequency;
     int cost_multiplier;
     int pack_minimum;
     int pack_maximum;
     spawn_data data;
     std::vector<std::string> conditions;
     time_duration starts;
     time_duration ends;
+    holiday event;
     bool lasts_forever() const {
         return ends <= 0_turns;
     }
     bool is_group() const {
         return group != mongroup_id();
     }
 
     MonsterGroupEntry( const mtype_id &id, int new_freq, int new_cost, int new_pack_min,
                        int new_pack_max, const spawn_data &new_data, const time_duration &new_starts,
-                       const time_duration &new_ends )
+                       const time_duration &new_ends, holiday new_event )
         : name( id )
         , group( mongroup_id() )
         , frequency( new_freq )
         , cost_multiplier( new_cost )
         , pack_minimum( new_pack_min )
         , pack_maximum( new_pack_max )
         , data( new_data )
         , starts( new_starts )
-        , ends( new_ends ) {
+        , ends( new_ends )
+        , event( new_event ) {
     }
 
     MonsterGroupEntry( const mongroup_id &id, int new_freq, int new_cost, int new_pack_min,
                        int new_pack_max, const spawn_data &new_data, const time_duration &new_starts,
-                       const time_duration &new_ends )
+                       const time_duration &new_ends, holiday new_event )
         : name( mtype_id() )
         , group( id )
         , frequency( new_freq )
         , cost_multiplier( new_cost )
         , pack_minimum( new_pack_min )
         , pack_maximum( new_pack_max )
         , data( new_data )
         , starts( new_starts )
-        , ends( new_ends ) {
+        , ends( new_ends )
+        , event( new_event ) {
     }
 };
 
 struct MonsterGroupResult {
     mtype_id name;
     int pack_size;
     spawn_data data;
 
     MonsterGroupResult() : name( mtype_id::NULL_ID() ), pack_size( 0 ) {
     }
 
     MonsterGroupResult( const mtype_id &id, int new_pack_size, const spawn_data &new_data )
         : name( id ), pack_size( new_pack_size ), data( new_data ) {
     }
 };
 
 struct MonsterGroup {
     mongroup_id name;
     mtype_id defaultMonster;
     FreqDef monsters;
     bool IsMonsterInGroup( const mtype_id &id ) const;
     bool is_animal = false;
     // replaces this group after a period of
     // time when exploring an unexplored portion of the map
     bool replace_monster_group = false;
     mongroup_id new_monster_group;
     time_duration monster_group_time = 0_turns;
     bool is_safe = false; /// Used for @ref mongroup::is_safe()
-    int freq_total = 0; // Default 1000 unless specified - max number to roll for spawns
+    int freq_total = 0; // max number to roll for spawns (non-event)
+    std::map<holiday, int> event_freq; // total freq for each event
+    // Get the total frequency of entries that are valid for the specified event.
+    // This includes entries that have an event of "none". By default, use the current holiday.
+    int event_adjusted_freq_total( holiday event = holiday::num_holiday ) const;
 };
 
 struct mongroup {
     mongroup_id type;
     // Note: position is not saved as such in the json
     // Instead, a vector of positions is saved for
     tripoint_om_sm pos;
     tripoint_abs_sm abs_pos; // position of the mongroup in absolute submap coordinates
     unsigned int radius = 1;
     unsigned int population = 1;
     tripoint_om_sm target; // location the horde is interested in.
     tripoint_abs_sm nemesis_target; // abs target for nemesis hordes
     int interest = 0; //interest to target in percents
     bool dying = false;
     bool horde = false;
     /** This property will be ignored if the vector is empty.
      *  Otherwise it will keep track of the individual monsters that
      *  are contained in this horde, and the population property will
      *  be ignored instead.
      */
     std::vector<monster> monsters;
 
     /** There are two types of hordes: "city", who try to stick around cities
      *  and return to them whenever possible.
      *  And "roam", who roam around the map randomly, not taking care to return
      *  anywhere.
      */
     std::string horde_behaviour;
     bool diffuse = false;   // group size ind. of dist. from center and radius invariant
     mongroup( const mongroup_id &ptype, const tripoint &ppos,
@@ -188,45 +196,43 @@ struct mongroup {
 
 class MonsterGroupManager
 {
     public:
         static void LoadMonsterGroup( const JsonObject &jo );
         static void LoadMonsterBlacklist( const JsonObject &jo );
         static void LoadMonsterWhitelist( const JsonObject &jo );
         static void FinalizeMonsterGroups();
         static MonsterGroupResult GetResultFromGroup( const mongroup_id &group, int *quantity = nullptr,
                 bool *mon_found = nullptr );
         static bool IsMonsterInGroup( const mongroup_id &group, const mtype_id &monster );
         static bool isValidMonsterGroup( const mongroup_id &group );
         static const mongroup_id &Monster2Group( const mtype_id &monster );
         static std::vector<mtype_id> GetMonstersFromGroup( const mongroup_id &group, bool from_subgroups );
         static const MonsterGroup &GetMonsterGroup( const mongroup_id &group );
         static const MonsterGroup &GetUpgradedMonsterGroup( const mongroup_id &group );
         /**
          * Gets a random monster, weighted by frequency.
          * Ignores cost multiplier.
          */
         static const mtype_id &GetRandomMonsterFromGroup( const mongroup_id &group );
 
         static void check_group_definitions();
 
         static void ClearMonsterGroups();
 
         static bool monster_is_blacklisted( const mtype_id &m );
 
         static bool is_animal( const mongroup_id &group );
 
-        static void extract_mons_from_subgroups();
-
     private:
         static std::map<mongroup_id, MonsterGroup> monsterGroupMap;
         using t_string_set = std::set<std::string>;
         static t_string_set monster_blacklist;
         static t_string_set monster_whitelist;
         static t_string_set monster_categories_blacklist;
         static t_string_set monster_categories_whitelist;
         static t_string_set monster_species_blacklist;
         static t_string_set monster_species_whitelist;
 
 };
 
 #endif // CATA_SRC_MONGROUP_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    bool is_group() const {
        return group != mongroup_id();
    }

        : name( id )
        , group( mongroup_id() )
        , frequency( new_freq )
        , cost_multiplier( new_cost )
        , pack_minimum( new_pack_min )
        , pack_maximum( new_pack_max )
        , data( new_data )
        , starts( new_starts )
        , ends( new_ends )
        , event( new_event ) {
    }

        : name( mtype_id() )
        , group( id )
        , frequency( new_freq )
        , cost_multiplier( new_cost )
        , pack_minimum( new_pack_min )
        , pack_maximum( new_pack_max )
        , data( new_data )
        , starts( new_starts )
        , ends( new_ends )
        , event( new_event ) {
    }

    bool IsMonsterInGroup( const mtype_id &id ) const;
    bool is_animal = false;
    // replaces this group after a period of
    // time when exploring an unexplored portion of the map
    bool replace_monster_group = false;
    mongroup_id new_monster_group;
    time_duration monster_group_time = 0_turns;
    bool is_safe = false; /// Used for @ref mongroup::is_safe()
    int freq_total = 0; // max number to roll for spawns (non-event)
    std::map<holiday, int> event_freq; // total freq for each event
    // Get the total frequency of entries that are valid for the specified event.
    // This includes entries that have an event of "none". By default, use the current holiday.
    int event_adjusted_freq_total( holiday event = holiday::num_holiday ) const;
};

struct mongroup {
    mongroup_id type;
    // Note: position is not saved as such in the json
    // Instead, a vector of positions is saved for
    tripoint_om_sm pos;
    tripoint_abs_sm abs_pos; // position of the mongroup in absolute submap coordinates
    unsigned int radius = 1;
    unsigned int population = 1;
    tripoint_om_sm target; // location the horde is interested in.
    tripoint_abs_sm nemesis_target; // abs target for nemesis hordes
    int interest = 0; //interest to target in percents
    bool dying = false;
    bool horde = false;
    /** This property will be ignored if the vector is empty.
     *  Otherwise it will keep track of the individual monsters that
     *  are contained in this horde, and the population property will
     *  be ignored instead.
     */
    std::vector<monster> monsters;

    /** There are two types of hordes: "city", who try to stick around cities
     *  and return to them whenever possible.
     *  And "roam", who roam around the map randomly, not taking care to return
     *  anywhere.
     */
    std::string horde_behaviour;
    bool diffuse = false;   // group size ind. of dist. from center and radius invariant
    mongroup( const mongroup_id &ptype, const tripoint &ppos,
              unsigned int prad, unsigned int ppop )
        : type( ptype )
        , pos( ppos )
        , radius( prad )
        , population( ppop ) {
    }

    int event_adjusted_freq_total( holiday event = holiday::num_holiday ) const;
};

struct mongroup {
    mongroup_id type;
    // Note: position is not saved as such in the json
    // Instead, a vector of positions is saved for
    tripoint_om_sm pos;
    tripoint_abs_sm abs_pos; // position of the mongroup in absolute submap coordinates
    unsigned int radius = 1;
    unsigned int population = 1;
    tripoint_om_sm target; // location the horde is interested in.
    tripoint_abs_sm nemesis_target; // abs target for nemesis hordes
    int interest = 0; //interest to target in percents
    bool dying = false;
    bool horde = false;
    /** This property will be ignored if the vector is empty.
     *  Otherwise it will keep track of the individual monsters that
     *  are contained in this horde, and the population property will
     *  be ignored instead.
     */
    std::vector<monster> monsters;

    /** There are two types of hordes: "city", who try to stick around cities
     *  and return to them whenever possible.
     *  And "roam", who roam around the map randomly, not taking care to return
     *  anywhere.
     */
    std::string horde_behaviour;
    bool diffuse = false;   // group size ind. of dist. from center and radius invariant
    mongroup( const mongroup_id &ptype, const tripoint &ppos,
              unsigned int prad, unsigned int ppop )
        : type( ptype )
        , pos( ppos )
        , radius( prad )
        , population( ppop ) {
    }

```


## base: 857ddb5:color.h

commit 857ddb580bf35b4eda80ec718e976d9ff5f98197 (2017-08-13): Implement deferred color loading.
file: src/color.h

### The change
```
diff --git a/src/color.h b/src/color.h
index a894bcb8e9..0fe97aacf4 100644
--- a/src/color.h
+++ b/src/color.h
@@ -373,57 +373,76 @@ class color_manager : public JsonSerializer, public JsonDeserializer
         color_manager() {};
 
         nc_color get( const color_id id ) const;
 
         nc_color get_invert( const nc_color color ) const;
         nc_color get_highlight( const nc_color color, const hl_enum bg ) const;
         nc_color get_random() const;
 
         color_id color_to_id( const nc_color color ) const;
         color_id name_to_id( const std::string &name ) const;
 
         std::string get_name( const nc_color color ) const;
         std::string id_to_name( const color_id id ) const;
 
         nc_color name_to_color( const std::string &name ) const;
 
         nc_color highlight_from_names( const std::string &name, const std::string &bg_name ) const;
 
         void load_default();
         void load_custom( const std::string &sPath = "" );
 
         void show_gui();
 
         using JsonSerializer::serialize;
         void serialize( JsonOut &json ) const override;
         void deserialize( JsonIn &jsin ) override;
 };
 
 color_manager &get_all_colors();
 
+/**
+ * For color values that are created *before* the color definitions are loaded
+ * from JSON. One can't use the macros (e.g. c_white) directly as they query
+ * the color_manager, which may not be initialized. Instead one has to use
+ * the color_id (e.g. def_c_white) and translate the id to an actual color
+ * later. This is done by this class: it stores the id and translates it
+ * when needed to the color value.
+ */
+class deferred_color
+{
+    private:
+        color_id id;
+    public:
+        deferred_color( const color_id id ) : id( id ) { }
+        operator nc_color() const {
+            return all_colors.get( id );
+        }
+};
+
 struct note_color {
     nc_color color;
     std::string name;
 };
 
 extern std::unordered_map<std::string, note_color> color_by_string_map;
 extern std::unordered_map<std::string, note_color> color_shortcuts;
 
 nc_color hilite( nc_color c );
 nc_color invert_color( nc_color c );
 nc_color red_background( nc_color c );
 nc_color white_background( nc_color c );
 nc_color green_background( nc_color c );
 nc_color yellow_background( nc_color c );
 nc_color magenta_background( nc_color c );
 nc_color cyan_background( nc_color c );
 
 nc_color color_from_string( const std::string &color );
 std::string string_from_color( const nc_color color );
 nc_color bgcolor_from_string( std::string color );
 nc_color get_color_from_tag( const std::string &s, const nc_color base_color );
 std::string get_tag_from_color( const nc_color color );
 
 nc_color get_note_color( std::string const &note_id );
 std::list<std::pair<std::string, std::string>> get_note_color_names();
 
 #endif


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        void deserialize( JsonIn &jsin ) override;
};

color_manager &get_all_colors();

/**
 * For color values that are created *before* the color definitions are loaded
 * from JSON. One can't use the macros (e.g. c_white) directly as they query
 * the color_manager, which may not be initialized. Instead one has to use
 * the color_id (e.g. def_c_white) and translate the id to an actual color
 * later. This is done by this class: it stores the id and translates it
 * when needed to the color value.
 */
class deferred_color
{
    private:
        color_id id;
    public:
        deferred_color( const color_id id ) : id( id ) { }
        operator nc_color() const {
            return all_colors.get( id );
        }

        operator nc_color() const {
            return all_colors.get( id );
        }

```


## base: 8b678c8:savegame.cpp

commit 8b678c8fbc51a9d6c762565fc8fbf9a64a90efb8 (2022-07-01): Add First Version of Portal Storm Dungeons (#58500)
file: src/savegame.cpp

### The change
```
diff --git a/src/savegame.cpp b/src/savegame.cpp
index 230eef87d9..cd52acd73e 100644
--- a/src/savegame.cpp
+++ b/src/savegame.cpp
@@ -1462,139 +1462,143 @@ void mission::serialize_all( JsonOut &json )
         e->serialize( json );
     }
     json.end_array();
 }
 
 void weather_manager::unserialize_all( JsonIn &jsin )
 {
     JsonObject w = jsin.get_object();
     w.read( "lightning", get_weather().lightning_active );
     w.read( "weather_id", get_weather().weather_id );
     w.read( "next_weather", get_weather().nextweather );
     w.read( "temperature", get_weather().temperature );
     w.read( "winddirection", get_weather().winddirection );
     w.read( "windspeed", get_weather().windspeed );
 }
 
 void global_variables::unserialize( JsonObject &jo )
 {
     jo.read( "global_vals", global_values );
 }
 
 void timed_event_manager::unserialize_all( JsonIn &jsin )
 {
     jsin.start_array();
     while( !jsin.end_array() ) {
         JsonObject jo = jsin.get_object();
         int type;
         time_point when;
         int faction_id;
         int strength;
-        tripoint_abs_sm where;
+        tripoint_abs_ms map_square;
+        tripoint_abs_sm map_point;
         std::string string_id;
         submap_revert revert;
         jo.read( "faction", faction_id );
-        jo.read( "map_point", where );
+        jo.read( "map_point", map_point );
+        jo.read( "map_square", map_square, false );
         jo.read( "strength", strength );
         jo.read( "string_id", string_id );
         jo.read( "type", type );
         jo.read( "when", when );
         point pt;
         for( JsonObject jp : jo.get_array( "revert" ) ) {
             revert.set_furn( pt, furn_id( jp.get_string( "furn" ) ) );
             revert.set_ter( pt, ter_id( jp.get_string( "ter" ) ) );
             revert.set_trap( pt, trap_id( jp.get_string( "trap" ) ) );
             if( pt.x++ < SEEX ) {
                 pt.x = 0;
                 pt.y++;
             }
         }
-        get_timed_events().add( static_cast<timed_event_type>( type ), when, faction_id, where, strength,
+        get_timed_events().add( static_cast<timed_event_type>( type ), when, faction_id, map_square,
+                                strength,
                                 string_id, revert );
     }
 }
 
 void game::serialize_master( std::ostream &fout )
 {
     fout << "# version " << savegame_version << std::endl;
     try {
         JsonOut json( fout, true ); // pretty-print
         json.start_object();
 
         json.member( "next_mission_id", next_mission_id );
         json.member( "next_npc_id", next_npc_id );
 
         json.member( "active_missions" );
         mission::serialize_all( json );
 
         json.member( "timed_events" );
         timed_event_manager::serialize_all( json );
 
         json.member( "factions", *faction_manager_ptr );
         json.member( "seed", seed );
 
         json.member( "weather" );
         json.start_object();
         json.member( "lightning", weather.lightning_active );
         json.member( "weather_id", weather.weather_id );
         json.member( "next_weather", weather.nextweather );
         json.member( "temperature", weather.temperature );
         json.member( "winddirection", weather.winddirection );
         json.member( "windspeed", weather.windspeed );
         json.end_object();
         json.end_object();
     } catch( const JsonError &e ) {
         debugmsg( "error saving to %s: %s", SAVE_MASTER, e.c_str() );
     }
 }
 
 void faction_manager::serialize( JsonOut &jsout ) const
 {
     std::vector<faction> local_facs;
     for( const auto &elem : factions ) {
         local_facs.push_back( elem.second );
     }
     jsout.write( local_facs );
 }
 
 void global_variables::serialize( JsonOut &jsout ) const
 {
     jsout.member( "global_vals", global_values );
 }
 
 void timed_event_manager::serialize_all( JsonOut &jsout )
 {
     jsout.start_array();
     for( const auto &elem : get_timed_events().events ) {
         jsout.start_object();
         jsout.member( "faction", elem.faction_id );
         jsout.member( "map_point", elem.map_point );
+        jsout.member( "map_square", elem.map_square );
         jsout.member( "strength", elem.strength );
         jsout.member( "string_id", elem.string_id );
         jsout.member( "type", elem.type );
         jsout.member( "when", elem.when );
         jsout.member( "revert" );
         jsout.start_array();
         for( int y = 0; y < SEEY; y++ ) {
             for( int x = 0; x < SEEX; x++ ) {
                 jsout.start_object();
                 point pt( x, y );
                 jsout.member( "furn", elem.revert.get_furn( pt ) );
                 jsout.member( "ter", elem.revert.get_ter( pt ) );
                 jsout.member( "trap", elem.revert.get_trap( pt ) );
                 jsout.end_object();
             }
         }
         jsout.end_array();
         jsout.end_object();
     }
     jsout.end_array();
 }
 
 void faction_manager::deserialize( JsonIn &jsin )
 {
     if( jsin.test_object() ) {
         // whoops - this recovers factions saved under the wrong format.
         jsin.start_object();
         while( !jsin.end_object() ) {
             faction add_fac;
             add_fac.id = faction_id( jsin.get_member_name() );


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        JsonIn jsin( fin );
        jsin.start_object();
        while( !jsin.end_object() ) {
            std::string name = jsin.get_member_name();
            if( name == "next_mission_id" ) {
                next_mission_id = jsin.get_int();
            } else if( name == "next_npc_id" ) {
                next_npc_id.deserialize( jsin.get_int() );
            } else if( name == "active_missions" ) {
                mission::unserialize_all( jsin );
            } else if( name == "factions" ) {
                jsin.read( *faction_manager_ptr );
            } else if( name == "seed" ) {
                jsin.read( seed );
            } else if( name == "weather" ) {
                weather_manager::unserialize_all( jsin );
            } else if( name == "timed_events" ) {
                timed_event_manager::unserialize_all( jsin );
            } else {
                // silently ignore anything else
                jsin.skip_value();
            }
        }

        JsonOut json( fout, true ); // pretty-print
        json.start_object();

        json.member( "next_mission_id", next_mission_id );
        json.member( "next_npc_id", next_npc_id );

        json.member( "active_missions" );
        mission::serialize_all( json );

        json.member( "timed_events" );
        timed_event_manager::serialize_all( json );

        json.member( "factions", *faction_manager_ptr );
        json.member( "seed", seed );

        json.member( "weather" );
        json.start_object();
        json.member( "lightning", weather.lightning_active );
        json.member( "weather_id", weather.weather_id );
        json.member( "next_weather", weather.nextweather );
        json.member( "temperature", weather.temperature );
        json.member( "winddirection", weather.winddirection );
        json.member( "windspeed", weather.windspeed );
        json.end_object();
        json.end_object();
    } catch( const JsonError &e ) {
        debugmsg( "error saving to %s: %s", SAVE_MASTER, e.c_str() );
    }
}

void faction_manager::serialize( JsonOut &jsout ) const
{
    std::vector<faction> local_facs;
    for( const auto &elem : factions ) {
        local_facs.push_back( elem.second );
    }
    jsout.write( local_facs );
}

void global_variables::serialize( JsonOut &jsout ) const
{
    jsout.member( "global_vals", global_values );
}

void timed_event_manager::serialize_all( JsonOut &jsout )
{
    jsout.start_array();
    for( const auto &elem : get_timed_events().events ) {
        jsout.start_object();
        jsout.member( "faction", elem.faction_id );
        jsout.member( "map_point", elem.map_point );
        jsout.member( "map_square", elem.map_square );
        jsout.member( "strength", elem.strength );
        jsout.member( "string_id", elem.string_id );
        jsout.member( "type", elem.type );
        jsout.member( "when", elem.when );
        jsout.member( "revert" );
        jsout.start_array();
        for( int y = 0; y < SEEY; y++ ) {
            for( int x = 0; x < SEEX; x++ ) {
                jsout.start_object();
                point pt( x, y );
                jsout.member( "furn", elem.revert.get_furn( pt ) );
                jsout.member( "ter", elem.revert.get_ter( pt ) );
                jsout.member( "trap", elem.revert.get_trap( pt ) );
                jsout.end_object();
            }
        }

```


## base: 598fd87:mission.cpp

commit 598fd87275104b77fc60a05a2df4f00fcbf0d3a3 (2022-10-12): Added mission wrap up for Find Monster goal
file: src/mission.cpp

### The change
```
diff --git a/src/mission.cpp b/src/mission.cpp
index d0791495a7..685bbe9ffe 100644
--- a/src/mission.cpp
+++ b/src/mission.cpp
@@ -14,60 +14,61 @@
 
 #include "avatar.h"
 #include "colony.h"
 #include "creature.h"
 #include "debug.h"
 #include "dialogue_chatbin.h"
 #include "enum_conversions.h"
 #include "game.h"
 #include "inventory.h"
 #include "item.h"
 #include "item_group.h"
 #include "item_stack.h"
 #include "kill_tracker.h"
 #include "map.h"
 #include "map_iterator.h"
 #include "monster.h"
 #include "npc.h"
 #include "npc_class.h"
 #include "overmap.h"
 #include "overmapbuffer.h"
 #include "point.h"
 #include "requirements.h"
 #include "string_formatter.h"
 #include "translations.h"
 #include "vehicle.h"
 #include "vpart_position.h"
 
 #define dbg(x) DebugLog((x),D_GAME) << __FILE__ << ":" << __LINE__ << ": "
 
 static const itype_id itype_null( "null" );
+static const efftype_id effect_pet( "pet" );
 
 static const mission_type_id mission_NULL( "NULL" );
 
 mission mission_type::create( const character_id &npc_id ) const
 {
     mission ret;
     ret.uid = g->assign_mission_id();
     ret.type = this;
     ret.npc_id = npc_id;
     ret.item_id = item_id;
     ret.item_count = item_count;
     ret.value = value;
     ret.follow_up = follow_up;
     ret.monster_species = monster_species;
     ret.monster_type = monster_type;
     ret.monster_kill_goal = monster_kill_goal;
 
     if( deadline_low != 0_turns || deadline_high != 0_turns ) {
         ret.deadline = calendar::turn + rng( deadline_low, deadline_high );
     } else {
         ret.deadline = calendar::turn_zero;
     }
 
     return ret;
 }
 
 std::string mission_type::tname() const
 {
     return name.translated();
 }
@@ -389,60 +390,74 @@ void mission::wrap_up()
                     player_character.consume_items( container_comp );
                 } else {
                     container_comp.emplace_back( container, type->item_count );
                     player_character.consume_items( container_comp );
                 }
             }
         }
         break;
 
         case MGOAL_FIND_ITEM: {
             const item item_sought( type->item_id );
             if( item_sought.is_software() ) {
                 int consumed = 0;
                 while( consumed < item_count ) {
                     if( player_character.consume_software_container( type->item_id ) ) {
                         consumed++;
                     } else {
                         debugmsg( "Tried to consume more software %s than available", type->item_id.c_str() );
                         break;
                     }
                 }
             } else {
                 comps.emplace_back( type->item_id, item_count );
                 player_character.consume_items( comps );
             }
         }
         break;
         case MGOAL_FIND_ANY_ITEM:
             player_character.remove_mission_items( uid );
             break;
+        case MGOAL_FIND_MONSTER: {
+            Creature *found_creature = g->get_creature_if( [&]( const Creature & critter ) {
+                const monster *const mon_ptr = dynamic_cast<const monster *>( &critter );
+                return mon_ptr && mon_ptr->mission_ids.count( uid );
+            } );
+            if( found_creature != nullptr ) {
+                monster *found_monster = found_creature->as_monster();
+                if( found_monster != nullptr ) {
+                    found_monster->mission_ids.erase( uid );
+                    found_monster->remove_effect( effect_pet );
+                    found_monster->friendly = 0;
+                }
+            }
+        }
         default:
             //Suppress warnings
             break;
     }
 
     type->end( this );
 }
 
 bool mission::is_complete( const character_id &_npc_id ) const
 {
     if( status == mission_status::success ) {
         return true;
     }
 
     avatar &player_character = get_avatar();
     switch( type->goal ) {
         case MGOAL_GO_TO: {
             const tripoint_abs_omt cur_pos = player_character.global_omt_location();
             return rl_dist( cur_pos, target ) <= 1;
         }
 
         case MGOAL_GO_TO_TYPE: {
             const auto cur_ter = overmap_buffer.ter( player_character.global_omt_location() );
             return ( cur_ter->get_type_id() == oter_type_str_id( type->target_id.str() ) );
         }
 
         case MGOAL_FIND_ITEM_GROUP: {
             inventory tmp_inv = player_character.crafting_inventory();
             std::vector<item *> items = std::vector<item *>();
             tmp_inv.dump( items );

```


## base: 604b633:bonuses.h

commit 604b633621f51cfb517fb5dbe5878b83d2fa3e34 (2019-12-09): Change functions that accept a JsonObject to take that as reference to const. (#35936)
file: src/bonuses.h

### The change
```
diff --git a/src/bonuses.h b/src/bonuses.h
index 1a1ca3c709..a2ebd5fa81 100644
--- a/src/bonuses.h
+++ b/src/bonuses.h
@@ -43,49 +43,49 @@ struct affected_type {
         bool operator<( const affected_type & ) const;
         bool operator==( const affected_type & ) const;
 
         affected_stat get_stat() const {
             return stat;
         }
 
         damage_type get_damage_type() const {
             return type;
         }
 
     private:
         affected_stat stat;
         damage_type type;
 };
 
 // This is the bonus we are indexing
 struct effect_scaling {
     scaling_stat stat;
     float scale;
 
     float get( const Character &u ) const;
 
     void load( JsonArray &jarr );
 };
 
 class bonus_container
 {
     public:
         bonus_container();
-        void load( JsonObject &jo );
+        void load( const JsonObject &jo );
         void load( JsonArray &jarr, bool mult );
 
         float get_flat( const Character &u, affected_stat stat, damage_type dt ) const;
         float get_flat( const Character &u, affected_stat stat ) const;
 
         float get_mult( const Character &u, affected_stat stat, damage_type dt ) const;
         float get_mult( const Character &u, affected_stat stat ) const;
 
         std::string get_description() const;
 
     private:
         using bonus_map = std::map<affected_type, std::vector<effect_scaling>>;
         /** All kinds of bonuses by types to damage, hit etc. */
         bonus_map bonuses_flat;
         bonus_map bonuses_mult;
 };
 
 #endif


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        void load( const JsonObject &jo );
        void load( JsonArray &jarr, bool mult );

        float get_flat( const Character &u, affected_stat stat, damage_type dt ) const;
        float get_flat( const Character &u, affected_stat stat ) const;

        float get_mult( const Character &u, affected_stat stat, damage_type dt ) const;
        float get_mult( const Character &u, affected_stat stat ) const;

        std::string get_description() const;

    private:
        using bonus_map = std::map<affected_type, std::vector<effect_scaling>>;
        /** All kinds of bonuses by types to damage, hit etc. */
        bonus_map bonuses_flat;
        bonus_map bonuses_mult;
};

#endif

```


## base: e8a4821:npctrade.cpp

commit e8a4821289d0e37b8e1a820be6a90bda3374bc2c (2022-04-26): npctrade: fix bionic installation prices (#57135)
file: src/npctrade.cpp

### The change
```
diff --git a/src/npctrade.cpp b/src/npctrade.cpp
index 79e8771c6f..515a67799e 100644
--- a/src/npctrade.cpp
+++ b/src/npctrade.cpp
@@ -122,60 +122,69 @@ std::vector<item_pricing> npc_trading::init_selling( npc &np )
 
     item &weapon = np.get_wielded_item();
     if(
         np.will_exchange_items_freely() &&
         !weapon.is_null() &&
         !weapon.has_flag( json_flag_NO_UNWIELD )
     ) {
         result.emplace_back( np, weapon, np.value( weapon ), false );
     }
 
     return result;
 }
 
 double npc_trading::net_price_adjustment( const Character &buyer, const Character &seller )
 {
     // Adjust the prices based on your social skill.
     // cap adjustment so nothing is ever sold below value
     ///\EFFECT_INT_NPC slightly increases bartering price changes, relative to your INT
 
     ///\EFFECT_BARTER_NPC increases bartering price changes, relative to your BARTER
 
     ///\EFFECT_INT slightly increases bartering price changes, relative to NPC INT
 
     ///\EFFECT_BARTER increases bartering price changes, relative to NPC BARTER
     double adjust = 0.05 * ( seller.int_cur - buyer.int_cur ) +
                     price_adjustment( seller.get_skill_level( skill_speech ) -
                                       buyer.get_skill_level( skill_speech ) );
     return std::max( adjust, 1.0 );
 }
 
+int npc_trading::bionic_install_price( Character &installer, Character &patient,
+                                       item_location const &bionic )
+{
+    return bionic->price( true ) * 2 +
+           ( bionic->is_owned_by( patient )
+             ? 0
+             : npc_trading::trading_price( patient, installer, { bionic, 1 } ) );
+}
+
 int npc_trading::adjusted_price( item const *it, int amount, Character const &buyer,
                                  Character const &seller )
 {
     double const adjust = npc_trading::net_price_adjustment( buyer, seller );
     faction const *const fac = buyer.is_npc() ? buyer.get_faction() : seller.get_faction();
 
     int price = it->price_no_contents( true );
     if( it->count_by_charges() and amount >= 0 ) {
         price /= it->charges;
         price *= amount;
     }
     if( buyer.is_npc() ) {
         price = buyer.as_npc()->value( *it, price );
     } else if( seller.is_npc() ) {
         price = seller.as_npc()->value( *it, price );
     }
 
     if( fac == nullptr || fac->currency != it->typeId() ) {
         return static_cast<int>( price * adjust );
     }
 
     return price;
 }
 
 int npc_trading::trading_price( Character const &buyer, Character const &seller,
                                 trade_selector::entry_t const &it )
 {
     int ret = 0;
     it.first->visit_items( [&]( const item * e, item * /* f */ ) {
         int const amount = e == it.first.get_item() ? it.second : -1;

```


## base: 00a6ca2:requirements.cpp

commit 00a6ca2f5610db55d5b78b9123f0ba28d127cc85 (2017-10-15): Implement type safe sprintf wrapper string_formatter
file: src/requirements.cpp

### The change
```
diff --git a/src/requirements.cpp b/src/requirements.cpp
index 0380dffefb..cdda27a73b 100644
--- a/src/requirements.cpp
+++ b/src/requirements.cpp
@@ -1,39 +1,39 @@
 #include "requirements.h"
 #include "json.h"
 #include "translations.h"
 #include "game.h"
 #include "player.h"
 #include "map.h"
 #include "debug.h"
 #include "inventory.h"
-#include "output.h"
+#include "string_formatter.h"
 #include "itype.h"
 #include "item_factory.h"
 #include <sstream>
 #include "calendar.h"
 #include <cmath>
 #include <algorithm>
 #include "generic_factory.h"
 
 static const trait_id trait_DEBUG_HS( "DEBUG_HS" );
 
 static std::map<requirement_id, requirement_data> requirements_all;
 
 /** @relates string_id */
 template<>
 bool string_id<requirement_data>::is_valid() const
 {
     return requirements_all.count( *this );
 }
 
 /** @relates string_id */
 template<>
 const requirement_data &string_id<requirement_data>::obj() const
 {
     const auto found = requirements_all.find( *this );
     if( found == requirements_all.end() ) {
         debugmsg( "Tried to get invalid requirements: %s", c_str() );
         static const requirement_data null_requirement{};
         return null_requirement;
     }
     return found->second;

```


## base: ad30138:item_factory.cpp

commit ad301388f3b6dce0a7445f7a2c7bfd0f17da3a89 (2021-09-14): Complain about missing pockets (#51491)
file: src/item_factory.cpp

### The change
```
diff --git a/src/item_factory.cpp b/src/item_factory.cpp
index a46d3fd7b8..36f49834d7 100644
--- a/src/item_factory.cpp
+++ b/src/item_factory.cpp
@@ -2600,105 +2600,114 @@ static bool has_only_special_pockets( const itype &def )
     return has_pocket_type( def.pockets, item_pocket::pocket_type::CORPSE ) &&
            has_pocket_type( def.pockets, item_pocket::pocket_type::MOD ) &&
            has_pocket_type( def.pockets, item_pocket::pocket_type::MIGRATION );
 }
 
 void Item_factory::check_and_create_magazine_pockets( itype &def )
 {
     // the item we're trying to migrate must actually have data for ammo
     if( def.magazines.empty() && !( def.magazine || def.tool ) ) {
         return;
     }
     if( def.tool && def.tool->ammo_id.empty() ) {
         // If tool has no ammo type it needs no magazine.
         return;
     }
     if( def.tool && def.tool->max_charges == 0 && def.magazines.empty() ) {
         // If tool has no charges nor magazines, it needs no magazine.
         return;
     }
     if( !has_only_special_pockets( def ) ) {
         // this means pockets were defined in json already
         // we assume they're good to go, or error elsewhere
         if( def.tool && def.tool->max_charges != 0 ) {
             // warn about redundant max_charges definition
             debugmsg( "Redundant max charge value specified for %s with magazine pocket.",
                       def.get_id().str() );
         }
         return;
     }
 
+    // Thing uses no ammo
+    if( def.magazine && def.magazine->type.empty() ) {
+        return;
+    }
+    if( def.tool && def.tool->ammo_id.empty() ) {
+        return;
+    }
+
     pocket_data mag_data;
     mag_data.holster = true;
     mag_data.volume_capacity = 200_liter;
     mag_data.max_contains_weight = 400_kilogram;
     mag_data.max_item_length = 2_km;
     mag_data.watertight = true;
     if( !def.magazines.empty() ) {
         mag_data.type = item_pocket::pocket_type::MAGAZINE_WELL;
         mag_data.rigid = false;
         ammotype default_ammo = ammotype::NULL_ID();
         if( def.tool ) {
             default_ammo = *def.tool->ammo_id.begin();
         }
         if( !default_ammo.is_null() ) {
             auto magazines_for_default_ammo = def.magazines.find( default_ammo );
             if( magazines_for_default_ammo == def.magazines.end() ) {
                 debugmsg( "item %s defines magazines but no magazine for its default ammo type",
                           def.get_id().str() );
             } else {
                 cata_assert( !magazines_for_default_ammo->second.empty() );
                 mag_data.default_magazine = *magazines_for_default_ammo->second.begin();
             }
         }
         for( const std::pair<const ammotype, std::set<itype_id>> &mag_pair : def.magazines ) {
             for( const itype_id &mag_type : mag_pair.second ) {
                 mag_data.item_id_restriction.insert( mag_type );
             }
         }
     } else {
         mag_data.type = item_pocket::pocket_type::MAGAZINE;
         mag_data.rigid = true;
         if( def.magazine ) {
             for( const ammotype &amtype : def.magazine->type ) {
                 mag_data.ammo_restriction.emplace( amtype, def.magazine->capacity );
             }
         }
         if( def.tool ) {
             for( const ammotype &amtype : def.tool->ammo_id ) {
                 mag_data.ammo_restriction.emplace( amtype, def.tool->max_charges );
             }
             def.tool->max_charges = 0;
             def.tool->def_charges = 0;
         }
     }
     def.pockets.push_back( mag_data );
+    debugmsg( _( "%s needs pocket definitions" ), def.get_id().str() );
 }
 
 void Item_factory::add_special_pockets( itype &def )
 {
     if( !has_pocket_type( def.pockets, item_pocket::pocket_type::CORPSE ) ) {
         def.pockets.emplace_back( item_pocket::pocket_type::CORPSE );
     }
     if( !has_pocket_type( def.pockets, item_pocket::pocket_type::MOD ) ) {
         def.pockets.emplace_back( item_pocket::pocket_type::MOD );
     }
     if( !has_pocket_type( def.pockets, item_pocket::pocket_type::MIGRATION ) ) {
         def.pockets.emplace_back( item_pocket::pocket_type::MIGRATION );
     }
 }
 
 enum class grip_val : int {
     BAD = 0,
     NONE = 1,
     SOLID = 2,
     WEAPON = 3,
     LAST = 4
 };
 template<>
 struct enum_traits<grip_val> {
     static constexpr grip_val last = grip_val::LAST;
 };
 enum class length_val : int {
     HAND = 0,
     SHORT = 1,
     LONG = 2,


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return has_pocket_type( def.pockets, item_pocket::pocket_type::CORPSE ) &&
           has_pocket_type( def.pockets, item_pocket::pocket_type::MOD ) &&
           has_pocket_type( def.pockets, item_pocket::pocket_type::MIGRATION );
}

void Item_factory::check_and_create_magazine_pockets( itype &def )
{
    // the item we're trying to migrate must actually have data for ammo
    if( def.magazines.empty() && !( def.magazine || def.tool ) ) {
        return;
    }

```


## base: c0ec9cf:melee.cpp

commit c0ec9cf6176cd0bd96c48985e180e951b4485ef5 (2025-07-19): Cannot trap a monster and use it as an infinite training dummy
file: src/melee.cpp

### The change
```
diff --git a/src/melee.cpp b/src/melee.cpp
index 159d58ffda..40a7051a5f 100644
--- a/src/melee.cpp
+++ b/src/melee.cpp
@@ -656,101 +656,106 @@ bool Character::melee_attack_abstract( Creature &t, bool allow_special,
                                     .option( "YES" )
                                     .option( "NO" )
                                     .option( "IGNORE" )
                                     .query()
                                     .action;
 
         if( action == "NO" ) {
             return false;
         }
         if( action == "IGNORE" ) {
             if( melee_warning_turn == calendar::turn_zero || melee_warning_turn <= calendar::turn ) {
                 melee_warning_turn = calendar::turn + 50_turns;
             }
         }
     }
 
     const bool hits = hit_spread >= 0;
 
     if( monster *m = t.as_monster() ) {
         cata::event e = cata::event::make<event_type::character_melee_attacks_monster>( getID(),
                         cur_weap.typeId(), hits, m->type->id );
         get_event_bus().send_with_talker( this, m, e );
     } else if( Character *c = t.as_character() ) {
         cata::event e = cata::event::make<event_type::character_melee_attacks_character>( getID(),
                         cur_weap.typeId(), hits, c->getID(), c->get_name() );
         get_event_bus().send_with_talker( this, c, e );
     }
 
     const int skill_training_cap = t.is_monster() ? t.as_monster()->type->melee_training_cap :
                                    MAX_SKILL;
+    // Practice melee and relevant weapon skill (if any) except when using CQB bionic, if the creature is a hallucination, if the creature cannot move,
+    // if the creature cannot take damage, or if the monster has already trained someone an excessive number of times.
+    const bool can_train_melee = !has_active_bionic( bio_cqb ) &&
+                                 !t.is_hallucination() &&
+                                 !t.has_flag( json_flag_CANNOT_MOVE ) &&
+                                 !t.has_flag( json_flag_CANNOT_TAKE_DAMAGE ) &&
+                                 t.times_combatted_player <= 100;
     Character &player_character = get_player_character();
     if( !hits ) {
         int stumble_pen = stumble( *this, cur_weapon );
         sfx::generate_melee_sound( pos_bub(), t.pos_bub(), false, false );
 
         const ma_technique miss_recovery = martial_arts_data->get_miss_recovery( *this );
 
         if( is_avatar() ) { // Only display messages if this is the player
 
             if( one_in( 2 ) ) {
                 const std::string reason_for_miss = get_miss_reason();
                 if( !reason_for_miss.empty() ) {
                     add_msg( reason_for_miss );
                 }
             }
 
             if( miss_recovery.id != tec_none ) {
                 add_msg( miss_recovery.avatar_message.translated(), t.disp_name() );
             } else if( stumble_pen >= 60 ) {
                 add_msg( m_bad, _( "You miss and stumble with the momentum." ) );
             } else if( stumble_pen >= 10 ) {
                 add_msg( _( "You swing wildly and miss." ) );
             } else {
                 add_msg( _( "You miss." ) );
             }
         } else if( player_character.sees( here, *this ) ) {
             if( miss_recovery.id != tec_none ) {
                 add_msg_if_npc( miss_recovery.npc_message.translated(), t.disp_name() );
             } else if( stumble_pen >= 60 ) {
                 add_msg( _( "%s misses and stumbles with the momentum." ), get_name() );
             } else if( stumble_pen >= 10 ) {
                 add_msg( _( "%s swings wildly and misses." ), get_name() );
             } else {
                 add_msg( _( "%s misses." ), get_name() );
             }
         }
 
-        // Practice melee and relevant weapon skill (if any) except when using CQB bionic, if the creature is a hallucination, or if the creature cannot move and take damage.
-        if( !has_active_bionic( bio_cqb ) && !t.is_hallucination() &&
-            !( t.has_flag( json_flag_CANNOT_MOVE ) &&
-               t.has_flag( json_flag_CANNOT_TAKE_DAMAGE ) ) ) {
+        if( can_train_melee ) {
+            t.times_combatted_player++;
             melee_train( *this, 2, std::min( 5, skill_training_cap ), cur_weap, attack_vector_id::NULL_ID() );
         }
 
         // Cap stumble penalty, heavy weapons are quite weak already
         move_cost += std::min( 60, stumble_pen );
         if( miss_recovery.id != tec_none ) {
             move_cost /= 2;
         }
 
         // trigger martial arts on-miss effects
         martial_arts_data->ma_onmiss_effects( *this );
     } else {
         melee::melee_stats.hit_count += 1;
         // Remember if we see the monster at start - it may change
         const bool seen = player_character.sees( here, t );
         // Start of attacks.
         const bool critical_hit = scored_crit( t.dodge_roll(), cur_weap );
         if( critical_hit ) {
             melee::melee_stats.actual_crit_count += 1;
         }
         // select target body part
         const bodypart_id &target_bp = t.select_body_part( -1, -1, can_attack_high(),
                                        hit_spread );
 
         const bool has_force_technique = !force_technique.str().empty();
 
         // Pick an attack + vector + contact area set
         // tuple matec_id, attack_vector, std::vector<sub_bodypart_str_id> ?
         // We need the tech for tech data, chosen vector to decide on the weapon <-> just use sbp_dummy for weapon techs?
         std::tuple<matec_id, attack_vector_id, sub_bodypart_str_id> attack;
@@ -875,64 +880,62 @@ bool Character::melee_attack_abstract( Creature &t, bool allow_special,
                         t.add_effect( effect_venom_dmg, 15_minutes );
                         t.add_effect( effect_venom_weaken, 5_minutes );
                     }
                     if( t.is_immune_effect( effect_venom_player2 ) ) {
                         add_msg_if_player( m_bad, _( "The %s is not affected by your venom" ), t.disp_name() );
                     } else {
                         add_msg_if_player( m_good, _( "You inject your venom into %s!" ), t.disp_name() );
                         if( x_in_y( 1, 4 ) ) {
                             t.add_effect( effect_stunned, 1_turns );
                         }
                     }
                 }
             }
             // Make a rather quiet sound, to alert any nearby monsters
             if( !is_quiet() ) { // check martial arts silence
                 //sound generated later
                 int volume = enchantment_cache->modify_value( enchant_vals::mod::ATTACK_NOISE, 8 );
                 sounds::sound( pos_bub(), volume, sounds::sound_t::combat, _( "whack!" ) );
             }
             std::string material = "flesh";
             if( t.is_monster() ) {
                 const monster *m = dynamic_cast<const monster *>( &t );
                 if( m->made_of( material_steel ) ) {
                     material = "steel";
                 }
             }
             sfx::generate_melee_sound( pos_bub(), t.pos_bub(), true, t.is_monster(), material );
             int dam = dealt_dam.total_damage();
             melee::melee_stats.damage_amount += dam;
 
-            // Practice melee and relevant weapon skill (if any) except when using CQB bionic, if the creature is a hallucination, or if the creature cannot move and take damage.
-            if( !has_active_bionic( bio_cqb ) && !t.is_hallucination() &&
-                !( t.has_flag( json_flag_CANNOT_MOVE ) &&
-                   t.has_flag( json_flag_CANNOT_TAKE_DAMAGE ) ) ) {
+            if( can_train_melee ) {
+                t.times_combatted_player++;
                 melee_train( *this, 5, std::min( 10, skill_training_cap ), cur_weap, vector_id );
             }
 
             // Treat monster as seen if we see it before or after the attack
             if( seen || player_character.sees( here, t ) ) {
                 std::string message = melee_message( technique, *this, dealt_dam );
                 player_hit_message( this, message, t, dam, critical_hit, technique.id != tec_none,
                                     dealt_dam.wp_hit );
             } else {
                 add_msg_player_or_npc( m_good, _( "You hit something." ),
                                        _( "<npcname> hits something." ) );
             }
 
             if( !specialmsg.empty() ) {
                 add_msg_if_player( m_neutral, specialmsg );
             }
 
             if( critical_hit ) {
                 // trigger martial arts on-crit effects
                 martial_arts_data->ma_oncrit_effects( *this );
             }
 
         }
 
         t.check_dead_state( &here );
 
         if( t.is_dead_state() ) {
             // trigger martial arts on-kill effects
             martial_arts_data->ma_onkill_effects( *this );
         }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return melee_attack_abstract( t, allow_special, force_technique, allow_unarmed, forced_movecost );
}

static const std::set<weapon_category_id> &wielded_weapon_categories( const Character &c )
{
    static const std::set<weapon_category_id> unarmed{ weapon_category_UNARMED };
    if( c.get_wielded_item() ) {
        return c.get_wielded_item()->typeId()->weapon_category;
    }

```
