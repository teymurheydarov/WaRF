# Batch cataclysm_fix: 34 candidates

## base: 742def1:vehicle.cpp

commit 742def19ff51f7264d5c4459a95e80c19af04d68 (2013-12-27): A newly created vehicle with random defects now has a chance to have blood splattered around one of its seats.
file: src/vehicle.cpp

### The change
```
diff --git a/src/vehicle.cpp b/src/vehicle.cpp
index 4b7b2a8d05..277570ce44 100644
--- a/src/vehicle.cpp
+++ b/src/vehicle.cpp
@@ -135,127 +135,135 @@ void vehicle::add_missing_frames()
             if(!found) {
                 //No frame here! Install one.
                 vehicle_part new_part;
                 new_part.setid("frame_vertical");
                 new_part.mount_dx = next_x;
                 new_part.mount_dy = next_y;
                 new_part.hp = vehicle_part_types["frame_vertical"].durability;
                 new_part.amount = 0;
                 new_part.blood = 0;
                 new_part.bigness = 0;
                 parts.push_back (new_part);
             }
         }
 
         locations_checked.insert(mount_location);
     }
 }
 
 void vehicle::save (std::ofstream &stout)
 {
     serialize(stout);
     stout << std::endl;
     return;
 }
 
 void vehicle::init_state(int init_veh_fuel, int init_veh_status)
 {
     bool destroyEngine = false;
     bool destroyTires = false;
     bool blood_covered = false;
+    bool blood_inside = false;
 
     std::map<std::string, int> consistent_bignesses;
 
     // veh_fuel_multiplier is percentage of fuel
     // 0 is empty, 100 is full tank, -1 is random 1% to 7%
     int veh_fuel_mult = init_veh_fuel;
     if (init_veh_fuel == - 1) {
         veh_fuel_mult = rng (1,7);
     }
     if (init_veh_fuel > 100) {
         veh_fuel_mult = 100;
     }
 
     // im assuming vehicles only spawn in active maps
     levx = g->levx;
     levy = g->levy;
 
     // veh_status is initial vehicle damage
     // -1 = light damage (DEFAULT)
     //  0 = undamaged
     //  1 = disabled, destroyed tires OR engine
     int veh_status = -1;
     if (init_veh_status == 0) {
         veh_status = 0;
     }
     if (init_veh_status == 1) {
      veh_status = 1;
      if (one_in(2)) {  // either engine or tires are destroyed
       destroyEngine = true;
      } else {
       destroyTires = true;
      }
     }
 
     //Provide some variety to non-mint vehicles
     if(veh_status != 0) {
 
         //Turn on lights on some vehicles
         if(one_in(20)) {
             lights_on = true;
         }
 
         //Turn flasher/overhead lights on separately (more likely since these are rarer)
         if(one_in(4)) {
             overhead_lights_on = true;
         }
 
         if(one_in(10)) {
             blood_covered = true;
         }
 
+        if(one_in(8)) {
+            blood_inside = true;
+        }
+
         //Fridge should always start out activated if present
         if(all_parts_with_feature("FRIDGE").size() > 0) {
             fridge_on = true;
         }
 
     }
 
     // Reactor should always start out activated if present
     std::vector<int> fuel_tanks = all_parts_with_feature(VPFLAG_FUEL_TANK);
     for(int p = 0; p < fuel_tanks.size(); p++) {
         if(part_info(fuel_tanks[p]).fuel_type == fuel_type_plutonium) {
             reactor_on = true;
             break;
         }
     }
 
+    bool blood_inside_set = false;
+    int blood_inside_x;
+    int blood_inside_y;
     for (int p = 0; p < parts.size(); p++)
     {
         if (part_flag(p, "VARIABLE_SIZE")){ // generate its bigness attribute.?
             if(consistent_bignesses.count(parts[p].id) < 1){
                 //generate an item for this type, & cache its bigness
                 item tmp (itypes[part_info(p).item], 0);
                 consistent_bignesses[parts[p].id] = tmp.bigness;
             }
             parts[p].bigness = consistent_bignesses[parts[p].id];
         }
         if (part_flag(p, "FUEL_TANK")) {   // set fuel status
           parts[p].amount = part_info(p).size * veh_fuel_mult / 100;
         }
 
         if (part_flag(p, "OPENABLE")) {    // doors are closed
             if(!parts[p].open && one_in(4)) {
               open(p);
             }
         }
         if (part_flag(p, "BOARDABLE")) {      // no passengers
             parts[p].remove_flag(vehicle_part::passenger_flag);
         }
 
         // initial vehicle damage
         if (veh_status == 0) {
             // Completely mint condition vehicle
             parts[p].hp= part_info(p).durability;
         } else {
          //a bit of initial damage :)
          //clamp 4d8 to the range of [8,20]. 8=broken, 20=undamaged.
@@ -270,61 +278,79 @@ void vehicle::init_state(int init_veh_fuel, int init_veh_status)
          else // new.
          {
             parts[p].hp= part_info(p).durability;
          }
 
          if (destroyEngine) { // vehicle is disabled because engine is dead
           if (part_flag(p, "ENGINE")) {
            parts[p].hp= 0;
           }
          }
          if (destroyTires) { // vehicle is disabled because flat tires
           if (part_flag(p, "WHEEL")) {
              parts[p].hp= 0;
           }
          }
 
          /* Bloodsplatter the front-end parts. Assume anything with x > 0 is
           * the "front" of the vehicle (since the driver's seat is at (0, 0).
           * We'll be generous with the blood, since some may disappear before
           * the player gets a chance to see the vehicle. */
          if(blood_covered && parts[p].mount_dx > 0) {
            if(one_in(3)) {
              //Loads of blood. (200 = completely red vehicle part)
              parts[p].blood = rng(200, 600);
            } else {
              //Some blood
              parts[p].blood = rng(50, 200);
            }
          }
 
+         if(blood_inside) {
+        // blood is splattered around (blood_inside_x, blood_inside_y),
+        // coords relative to mount point; the center is always a seat
+            if (blood_inside_set) {
+                int distSq = pow((blood_inside_x - parts[p].mount_dx), 2) + \
+                             pow((blood_inside_y - parts[p].mount_dy), 2);
+                if (distSq <= 1) {
+                    parts[p].blood = rng(200, 400) - distSq*100; 
+                }
+            } else if (part_flag(p, "SEAT")) {
+                // Set the center of the bloody mess inside
+                blood_inside_x = parts[p].mount_dx; 
+                blood_inside_y = parts[p].mount_dy;
+                blood_inside_set = true;
+            }
+         }
+
         }
+
     }
 }
 /**
  * Smashes up a vehicle that has already been placed; used for generating
  * very damaged vehicles. Additionally, any spot where two vehicles overlapped
  * (ie, any spot with multiple frames) will be completely destroyed, as that
  * was the collision point.
  */
 void vehicle::smash() {
     for (int part_index = 0; part_index < parts.size(); part_index++) {
         //Skip any parts already mashed up
         if(parts[part_index].hp == 0) {
             continue;
         }
 
         vehicle_part next_part = parts[part_index];
         std::vector<int> parts_in_square = parts_at_relative(next_part.mount_dx, next_part.mount_dy);
         int structures_found = 0;
         for (int square_part_index = 0; square_part_index < parts_in_square.size(); square_part_index++) {
             if (part_info(parts_in_square[square_part_index]).location == part_location_structure) {
                 structures_found++;
             }
         }
 
         if(structures_found > 1) {
             //Destroy everything in the square
             for (int square_part_index = 0; square_part_index < parts_in_square.size(); square_part_index++) {
                 parts[parts_in_square[square_part_index]].hp = 0;
             }
             continue;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        JsonIn jsin(derp);
        try {
            deserialize(jsin);
        } catch (std::string jsonerr) {
            debugmsg("Bad vehicle json\n%s", jsonerr.c_str() );
        }

                item tmp (itypes[part_info(p).item], 0);
                consistent_bignesses[parts[p].id] = tmp.bigness;
            }
            parts[p].bigness = consistent_bignesses[parts[p].id];
        }
        if (part_flag(p, "FUEL_TANK")) {   // set fuel status
          parts[p].amount = part_info(p).size * veh_fuel_mult / 100;
        }

        if (part_flag(p, "OPENABLE")) {    // doors are closed
            if(!parts[p].open && one_in(4)) {
              open(p);
            }
        }
        if (part_flag(p, "BOARDABLE")) {      // no passengers
            parts[p].remove_flag(vehicle_part::passenger_flag);
        }

        // initial vehicle damage
        if (veh_status == 0) {
            // Completely mint condition vehicle
            parts[p].hp= part_info(p).durability;
        } else {
         //a bit of initial damage :)
         //clamp 4d8 to the range of [8,20]. 8=broken, 20=undamaged.
         int broken = 8, unhurt = 20;
         int roll = dice(4,8);
         if(roll < unhurt){
            if (roll <= broken)
               parts[p].hp= 0;
            else
               parts[p].hp= ((float)(roll-broken) / (unhurt-broken)) * part_info(p).durability;
            }
         else // new.
         {
            parts[p].hp= part_info(p).durability;
         }

         if (destroyEngine) { // vehicle is disabled because engine is dead
          if (part_flag(p, "ENGINE")) {
           parts[p].hp= 0;
          }

```

### The later fix (248f682789af007747866a2bbd2d7e2030aec42e, 2 days later): fix build error for uninitialized variables
```
248f682789af007747866a2bbd2d7e2030aec42e
2013-12-29
fix build error for uninitialized variables



diff --git a/src/vehicle.cpp b/src/vehicle.cpp
index 69b7bcfbf6..b009336fa5 100644
--- a/src/vehicle.cpp
+++ b/src/vehicle.cpp
@@ -240,12 +240,12 @@ void vehicle::init_state(int init_veh_fuel, int init_veh_status)
             break;
         }
     }
 
     bool blood_inside_set = false;
-    int blood_inside_x;
-    int blood_inside_y;
+    int blood_inside_x = 0;
+    int blood_inside_y = 0;
     for (int p = 0; p < parts.size(); p++)
     {
         if (part_flag(p, "VARIABLE_SIZE")){ // generate its bigness attribute.?
             if(consistent_bignesses.count(parts[p].id) < 1){
                 //generate an item for this type, & cache its bigness

```


## base: 5084a57:monmove.cpp

commit 5084a570ce58be056be2ebd4c024f7f41929fe68 (2015-01-01): Working monster infighting (based on species)
file: src/monmove.cpp

### The change
```
diff --git a/src/monmove.cpp b/src/monmove.cpp
index 9057ab626f..8f7e1f8c62 100644
--- a/src/monmove.cpp
+++ b/src/monmove.cpp
@@ -58,61 +58,61 @@ bool monster::can_move_to(int x, int y) const
             return false;
 
         // don't enter fire or electricity ever
         const field &local_field = g->m.field_at(x, y);
         if (local_field.findField(fd_fire) || local_field.findField(fd_electricity))
             return false;
     }
     return true;
 }
 
 // Resets plans (list of squares to visit) and builds it as a straight line
 // to the destination (x,y). t is used to choose which eligible line to use.
 // Currently, this assumes we can see (x,y), so shouldn't be used in any other
 // circumstance (or else the monster will "phase" through solid terrain!)
 void monster::set_dest(int x, int y, int &t)
 {
  plans.clear();
 // TODO: This causes a segfault, once in a blue moon!  Whyyyyy.
  plans = line_to(_posx, _posy, x, y, t);
 }
 
 // Move towards (x,y) for f more turns--generally if we hear a sound there
 // "Stupid" movement; "if (wandx < posx) posx--;" etc.
 void monster::wander_to(int x, int y, int f)
 {
  wandx = x;
  wandy = y;
  wandf = f;
 }
 
-void monster::plan(const std::vector<int> &friendlies)
+void monster::plan(const mfactions &factions)
 {
     // Bots (currently only hacked ones) are more intelligent than most living stuff
     bool electronic = friendly != 0 && has_flag( MF_ELECTRONIC );
     int closest = -1;
     float dist = 1000;
     int bresenham_slope = 0;
     int selected_slope = 0;
     bool fleeing = false;
     bool docile = friendly != 0 && has_effect( "docile" );
 
     if( friendly != 0 && !docile ) { // Target unfriendly monsters
         if( electronic ) {
             dist = 8.6f; // Tank drone 60 tiles away, moose 16 or boomer 33
         }
         for( int i = 0, numz = g->num_zombies(); i < numz; i++ ) {
             monster *tmp = &( g->zombie( i ) );
             if( tmp->friendly == 0 ) {
                 int d = rl_dist( posx(), posy(), tmp->posx(), tmp->posy() );
                 float rating = !electronic ? d : d / std::max( tmp->power_rating(), 0.00001f );
                 int sightrange = vision_range( tmp->posx(), tmp->posy() );
                 if( g->m.sees(posx(), posy(), tmp->posx(), tmp->posy(), sightrange, bresenham_slope ) && 
                     rating < dist ) {
                         closest = -3 - i;
                         dist = rating;
                         selected_slope = bresenham_slope;
                 }
             }
         }
     }
 
@@ -127,75 +127,80 @@ void monster::plan(const std::vector<int> &friendlies)
             // Chase the player.
             closest = -2;
             selected_slope = bresenham_slope;
         }
     }
 
     if( !docile ) {
         for( size_t i = 0; i < g->active_npc.size(); i++ ) {
             npc *me = (g->active_npc[i]);
             int medist = rl_dist(posx(), posy(), me->posx, me->posy);
             int sightrange = vision_range( me->posx, me->posy );
             if( ( medist < dist || (!fleeing && is_fleeing(*me))) &&
                   ( can_see() &&
                     g->m.sees( posx(), posy(), me->posx, me->posy, sightrange, bresenham_slope) ) ) {
                 if( is_fleeing( *me ) ) {
                     fleeing = true;
                     set_dest(posx() * 2 - me->posx, posy() * 2 - me->posy, bresenham_slope);
                     dist = !electronic ? medist : medist / std::max( me->power_rating(), 0.00001f );
                 } else if( attitude( me ) == MATT_ATTACK ) {
                     closest = i;
                     selected_slope = bresenham_slope;
                     dist = !electronic ? medist : medist / std::max( me->power_rating(), 0.00001f );
                 }
             }
         }
     }
 
     if( !fleeing ) {
         fleeing = attitude() == MATT_FLEE;
         if( friendly == 0 && can_see() ) {
-            for( auto &friendlie : friendlies ) {
-                const int i = friendlie;
-                monster *mon = &(g->zombie(i));
-                int mondist = rl_dist(posx(), posy(), mon->posx(), mon->posy());
-                int sightrange = vision_range( mon->posx(), mon->posy() );
-                if (mondist < dist &&
+            for( const auto &faction : factions ) {
+                if( faction.first == *type->species.begin() ) {
+                    continue;
+                }
+
+                for( int i : faction.second ) { // mon indices
+                    monster *mon = &( g->zombie( i ) );
+                    int mondist = rl_dist(posx(), posy(), mon->posx(), mon->posy());
+                    int sightrange = vision_range( mon->posx(), mon->posy() );
+                    if (mondist < dist &&
                         g->m.sees(posx(), posy(), mon->posx(), mon->posy(), sightrange, bresenham_slope)) {
-                    dist = mondist;
-                    if (fleeing) {
-                        wandx = posx() * 2 - mon->posx();
-                        wandy = posy() * 2 - mon->posy();
-                        wandf = 40;
-                    } else {
-                        closest = -3 - i;
-                        selected_slope = bresenham_slope;
+                        dist = mondist;
+                        if (fleeing) {
+                            wandx = posx() * 2 - mon->posx();
+                            wandy = posy() * 2 - mon->posy();
+                            wandf = 40;
+                        } else {
+                            closest = -3 - i;
+                            selected_slope = bresenham_slope;
+                        }
                     }
                 }
             }
         }
 
         if (one_in(2)) {//random for the diversity of the trajectory
             ++selected_slope;
         } else {
             --selected_slope;
         }
         if (closest == -2) {            
             set_dest(g->u.posx, g->u.posy, selected_slope);
         } else if (closest <= -3) {
             set_dest(g->zombie(-3 - closest).posx(), g->zombie(-3 - closest).posy(), selected_slope);
         } else if (closest >= 0) {
             set_dest(g->active_npc[closest]->posx, g->active_npc[closest]->posy, selected_slope);
         }
     }
     
     if( closest == -1 && friendly > 0 && one_in(3)) {
             // Grow restless with no targets
             friendly--;
     } else if( closest == -1 && friendly < 0 && sees_player( bresenham_slope ) ) {
         if( rl_dist( posx(), posy(), g->u.posx, g->u.posy ) > 2 ) {
             set_dest(g->u.posx, g->u.posy, bresenham_slope);
         } else {
             plans.clear();
         }
     }
     // If we're not adjacent to the start of our plan path, don't act on it.
@@ -253,92 +258,91 @@ void monster::move()
                 (ma.*type->sp_attack[i])(this, i);
             }
         }
     }
     if (moves < 0) {
         return;
     }
     if (!move_effects()) {
         moves = 0;
         return;
     }
     if (has_flag(MF_IMMOBILE)) {
         moves = 0;
         return;
     }
     if (has_effect("stunned")) {
         stumble(false);
         moves = 0;
         return;
     }
     if (friendly != 0) {
         if (friendly > 0) {
             friendly--;
         }
         friendly_move();
         return;
     }
 
     bool moved = false;
     point next;
-    int mondex = (!plans.empty() ? g->mon_at(plans[0].x, plans[0].y) : -1);
 
-    monster_attitude current_attitude = attitude();
-    if (friendly == 0) {
-        current_attitude = attitude(&(g->u));
-    }
-    // If our plans end in a player, set our attitude to consider that player
-    if (!plans.empty()) {
+    // Default to attitude to player, like before infighting
+    monster_attitude current_attitude = attitude( &(g->u) );
+    if( !plans.empty() ) {
         if (plans.back().x == g->u.posx && plans.back().y == g->u.posy) {
-            current_attitude = attitude(&(g->u));
+            current_attitude = attitude( &(g->u) );
         } else {
-            for (auto &i : g->active_npc) {
-                if (plans.back().x == i->posx && plans.back().y == i->posy) {
-                    current_attitude = attitude(i);
+            for( auto &i : g->active_npc ) {
+                if( plans.back().x == i->posx && plans.back().y == i->posy ) {
+                    current_attitude = attitude( i );
                 }
             }
         }
     }
 
-    if (current_attitude == MATT_IGNORE ||
-          (current_attitude == MATT_FOLLOW && plans.size() <= MONSTER_FOLLOW_DIST)) {
+    if( current_attitude == MATT_IGNORE ||
+        (current_attitude == MATT_FOLLOW && plans.size() <= MONSTER_FOLLOW_DIST) ) {
         moves -= 100;
         stumble(false);
         return;
     }
 
+    int mondex = !plans.empty() ? g->mon_at( plans[0].x, plans[0].y ) : -1;
+    auto mon_att = mondex != -1 ? attitude_to( g->zombie( mondex ) ) : A_HOSTILE;
+
     if( !plans.empty() &&
-        (mondex == -1 || g->zombie(mondex).friendly != 0 || has_flag(MF_ATTACKMON)) &&
-        (can_move_to(plans[0].x, plans[0].y) ||
-         (plans[0].x == g->u.posx && plans[0].y == g->u.posy) ||
-         ( (has_flag(MF_BASHES) || has_flag(MF_BORES)) &&
-          g->m.bash_rating(bash_estimate(), plans[0].x, plans[0].y) >= 0) ) ) {
+        ( mon_att == A_HOSTILE || has_flag(MF_ATTACKMON) ) &&
+        ( can_move_to( plans[0].x, plans[0].y ) ||
+          ( plans[0].x == g->u.posx && plans[0].y == g->u.posy ) ||
+          ( ( has_flag( MF_BASHES ) || has_flag( MF_BORES ) ) &&
+          g->m.bash_rating( bash_estimate(), plans[0].x, plans[0].y) >= 0 ) ) ) {
         // CONCRETE PLANS - Most likely based on sight
         next = plans[0];
         moved = true;
     } else if (has_flag(MF_SMELLS)) {
         // No sight... or our plans are invalid (e.g. moving through a transparent, but
         //  solid, square of terrain).  Fall back to smell if we have it.
         plans.clear();
         point tmp = scent_move();
         if (tmp.x != -1) {
             next = tmp;
             moved = true;
         }
     }
     if (wandf > 0 && !moved) { // No LOS, no scent, so as a fall-back follow sound
         plans.clear();
         point tmp = wander_next();
         if (tmp.x != posx() || tmp.y != posy()) {
             next = tmp;
             moved = true;
         }
     }
 
     // Finished logic section.  By this point, we should have chosen a square to
     //  move to (moved = true).
     if (moved) { // Actual effects of moving to the square we've chosen
         // Note: The below works because C++ in A() || B() won't call B() if A() is true
         int& x = next.x; int& y = next.y; // Define alias for x and y
         bool did_something = attack_at(x, y) || bash_at(x, y) || move_to(x, y);
         if(!did_something) {
             moves -= 100; // If we don't do this, we'll get infinite loops.
@@ -691,88 +695,85 @@ int monster::group_bash_skill( point target )
             if( !helpermon.has_flag(MF_GROUP_BASH) || helpermon.is_hallucination() ) {
                 connected = false;
                 break;
             }
         }
         if( !connected ) {
             continue;
         }
         // If we made it here, the last monster checked was the candidate.
         monster &helpermon = g->zombie( mondex );
         // Contribution falls off rapidly with distance from target.
         bashskill += helpermon.bash_skill() / rl_dist( candidate, target );
     }
 
     return bashskill;
 }
 
 int monster::attack_at(int x, int y) {
 
     if (has_effect("pacified")) return 0;
 
     int mondex = g->mon_at(x, y);
     int npcdex = g->npc_at(x, y);
 
     if(x == g->u.posx && y == g->u.posy) {
         melee_attack(g->u);
         return 1;
     }
 
     if(mondex != -1) {
-        // Currently, there are only pro-player and anti-player groups,
-        // this makes it easy for us.
         monster& mon = g->zombie(mondex);
 
         // Don't attack yourself.
         if(&mon == this) {
             return 0;
         }
 
         // Special case: Target is hallucination
         if(mon.is_hallucination()) {
             mon.die( nullptr );
 
             // We haven't actually attacked anything, i.e. we can still do things.
             // Hallucinations(obviously) shouldn't affect the way real monsters act.
             return 0;
         }
 
         // With no melee dice, we can't attack, but we had to process until here
         // because hallucinations require no melee dice to destroy.
         if(type->melee_dice <= 0) {
             return 0;
         }
 
-        bool is_enemy = mon.friendly != friendly;
-        is_enemy = is_enemy || has_flag(MF_ATTACKMON); // I guess the flag means all monsters are enemies?
-
-        if(is_enemy) {
+        auto attitude = attitude_to( mon );
+        // MF_ATTACKMON == hulk behavior, whack everything in your way
+        if( attitude == A_HOSTILE || has_flag( MF_ATTACKMON ) ) {
             hit_monster(mon);
             return 1;
         }
     } else if(npcdex != -1  && type->melee_dice > 0) {
         // For now we're always attacking NPCs that are getting into our
         // way. This is consistent with how it worked previously, but
         // later on not hitting allied NPCs would be cool.
         melee_attack(*g->active_npc[npcdex]);
         return 1;
     }
 
     // Nothing to attack.
     return 0;
 }
 
 int monster::move_to(int x, int y, bool force)
 {
     // Make sure that we can move there, unless force is true.
     if(!force) if(!g->is_empty(x, y) || !can_move_to(x, y)) {
         return 0;
     }
 
     if (!plans.empty()) {
         plans.erase(plans.begin());
     }
 
     if (!force) {
         moves -= calc_movecost(posx(), posy(), x, y);
     }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        return bash_skill();
    }
    int bashskill = 0;

    // pileup = more bashskill, but only help bashing mob directly infront of target
    const int max_helper_depth = 5;
    const std::vector<point> bzone = get_bashing_zone( target, pos(), max_helper_depth );

    for( point candidate : bzone ) {
        // Drawing this line backwards excludes the target and includes the candidate.
        std::vector<point> path_to_target = line_to( target.x, target.y,
                                                     candidate.x, candidate.y, 0);
        bool connected = true;
        int mondex = -1;
        for( point in_path : path_to_target ) {
            // If any point in the line from zombie to target is not a cooperating zombie,
            // it can't contribute.
            mondex = g->mon_at( in_path );
            if( mondex == -1 ) {
                connected = false;
                break;
            }
            monster &helpermon = g->zombie( mondex );
            if( !helpermon.has_flag(MF_GROUP_BASH) || helpermon.is_hallucination() ) {
                connected = false;
                break;
            }
        }

```

### The later fix (34c236d84304a95d04bd5e63e0bf28e7fce2c523, 156 days later): Fix zeds not pushing
```
34c236d84304a95d04bd5e63e0bf28e7fce2c523
2015-06-06
Fix zeds not pushing



diff --git a/src/monmove.cpp b/src/monmove.cpp
index fed35383e5..b7e3ec74ca 100644
--- a/src/monmove.cpp
+++ b/src/monmove.cpp
@@ -398,11 +398,11 @@ void monster::move()
 
     int mondex = !plans.empty() ? g->mon_at( plans[0] ) : -1;
     auto mon_att = mondex != -1 ? attitude_to( g->zombie( mondex ) ) : A_HOSTILE;
 
     if( !plans.empty() &&
-        ( mon_att == A_HOSTILE || has_flag( MF_ATTACKMON ) ) &&
+        ( mon_att == A_HOSTILE || has_flag( MF_ATTACKMON ) || has_flag( MF_PUSH_MON ) ) &&
         ( can_move_to( plans[0] ) ||
           ( plans[0] == g->u.pos3() ) ||
           ( ( has_flag( MF_BASHES ) || has_flag( MF_BORES ) ) &&
             g->m.bash_rating( bash_estimate(), plans[0] ) >= 0 ) ) ) {
         // CONCRETE PLANS - Most likely based on sight
@@ -1034,57 +1034,61 @@ bool monster::push_to( const tripoint &p )
         tripoint dest( p.x + dx, p.y + dy, p.z );
         // Pushing forward is easier than pushing aside
         const int direction_penalty = abs( dx - dir.x ) + abs( dy + dir.y );
         if( g->critter_at( dest ) != nullptr ) {
             // No chain pushing (yet?)
+            // Still gives a chance to trample
             return false;
         }
 
         // Pushing into cars/windows etc. is harder
         const int movecost_penalty = g->m.move_cost( dest ) - 2;
         if( movecost_penalty <= -2 ) {
-
             // Can't push into unpassable terrain
             return false;
         }
 
         return attack >= defend + direction_penalty + movecost_penalty;
     };
 
-    bool success = false;
+    bool pushed = false;
     // 3 is arbitrary
     for( size_t i = 0; i < 3; i++ ) {
         const int dx = rng( -1, 1 );
         const int dy = rng( -1, 1 );
         if( push_roll( dx, dy ) ) {
             dir.x = dx;
             dir.y = dy;
-            success = true;
+            pushed = true;
         }
     }
 
-    if( !success ) {
-        if( attack < 2 * defend + 4 ) {
+    if( !pushed ) {
+        if( attack < 2 * defend ) {
             return false;
         }
 
-        // Trample over a much weaker zed
+        // Trample over a much weaker zed (or one with worse rolls)
         dir = pos() - p;
     }
 
     const tripoint dest = p + dir;
     if( dest != pos() ) {
-        critter->setpos( p + dir );
+        critter->setpos( dest );
         move_to( p );
     } else {
-        // Pushing zed onto own position is trampling
+        // Pushing the other zed onto own position is trampling
         g->swap_critters( *critter, *this );
-        critter->add_effect( "downed", 1 );
+        critter->add_effect( "downed", rng( 0, 2 ) );
+        if( g->u.sees( *critter ) ) {
+            add_msg( m_warning, _("The %s tramples %s"),
+                     name().c_str(), critter->disp_name().c_str() );
+        }
     }
 
     critter->moves -= 100;
-    moves -= std::max( 0, 100 - 10 * ( attack - defend ) );
+    moves -= std::max( 100, 200 - 10 * ( attack - defend ) );
     return true;
 }
 
 /* Random walking even when we've moved
  * To simulate zombie stumbling and ineffective movement

```


## base: 71170b4:monster.cpp

commit 71170b4b5a62cc693850b4b4c270915e3412ce46 (2015-07-14): Improve handling of hallucinations and pacification
file: src/monster.cpp

### The change
```
diff --git a/src/monster.cpp b/src/monster.cpp
index 6f65048efc..977c7ed76a 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -549,60 +549,65 @@ Creature *monster::attack_target()
     if( plans.empty() ) {
         return nullptr;
     }
 
     Creature *target = g->critter_at( move_target() );
     if( target == nullptr || target == this ||
         attitude_to( *target ) == Creature::A_FRIENDLY || !sees(*target) ) {
         return nullptr;
     }
 
     return target;
 }
 
 bool monster::is_fleeing(player &u) const
 {
  if (has_effect("run"))
   return true;
  monster_attitude att = attitude(&u);
  return (att == MATT_FLEE ||
          (att == MATT_FOLLOW && rl_dist( pos3(), u.pos3() ) <= 4));
 }
 
 Creature::Attitude monster::attitude_to( const Creature &other ) const
 {
     const auto m = dynamic_cast<const monster *>( &other );
     const auto p = dynamic_cast<const player *>( &other );
     if( m != nullptr ) {
         if( m == this ) {
             return A_FRIENDLY;
         }
+        if( m->is_hallucination() && !is_player() ) {
+            // Let monsters "trample" hallucinations of friendly monsters
+            return A_HOSTILE;
+        }
+
         auto faction_att = faction.obj().attitude( m->faction );
         if( ( friendly != 0 && m->friendly != 0 ) ||
             ( friendly == 0 && m->friendly == 0 && faction_att == MFA_FRIENDLY ) ) {
             // Friendly (to player) monsters are friendly to each other
             // Unfriendly monsters go by faction attitude
             return A_FRIENDLY;
         } else if( ( friendly == 0 && m->friendly == 0 && faction_att == MFA_NEUTRAL ) ||
                      morale < 0 || anger < 10 ) {
             // Stuff that won't attack is neutral to everything
             return A_NEUTRAL;
         } else {
             return A_HOSTILE;
         }
     } else if( p != nullptr ) {
         switch( attitude( const_cast<player *>( p ) ) ) {
             case MATT_FRIEND:
                 return A_FRIENDLY;
             case MATT_FPASSIVE:
             case MATT_FLEE:
             case MATT_IGNORE:
             case MATT_FOLLOW:
             case MATT_ZLAVE:
                 return A_NEUTRAL;
             case MATT_ATTACK:
                 return A_HOSTILE;
             case MATT_NULL:
             case NUM_MONSTER_ATTITUDES:
                 break;
         }
     }
@@ -1904,54 +1909,57 @@ void monster::init_from_item( const item &itm )
 
 item monster::to_item() const
 {
     if( type->revert_to_itype.empty() ) {
         return item();
     }
     // Birthday is wrong, but the item created here does not use it anyway (I hope).
     item result( type->revert_to_itype, calendar::turn );
     const int damfac = std::max( 1, 5 * hp / type->hp ); // 1 ... 5 (or more for some monsters with hp > type->hp)
     result.damage = std::max( 0, 5 - damfac ); // 4 ... 0
     return result;
 }
 
 float monster::power_rating() const
 {
     float ret = get_size() - 1; // Zed gets 1, cat -1, hulk 3
     ret += has_flag( MF_ELECTRONIC ) ? 2 : 0; // Robots tend to have guns
     // Hostile stuff gets a big boost
     // Neutral moose will still get burned if it comes close
     return ret;
 }
 
 void monster::on_dodge( Creature*, int )
 {
     // Currently does nothing, later should handle faction relations
 }
 
 void monster::on_hit( Creature *source, body_part,
                       int, projectile const* const proj )
 {
-    type->sp_defense( this, source, proj );
+    if( !is_hallucination() ) {
+        type->sp_defense( this, source, proj );
+    }
+
     check_dead_state();
     // TODO: Faction relations
 }
 
 body_part monster::get_random_body_part( bool ) const
 {
     return bp_torso;
 }
 
 int monster::get_hp_max( hp_part ) const
 {
     return type->hp;
 }
 
 int monster::get_hp_max() const
 {
     return type->hp;
 }
 
 std::string monster::get_material() const
 {
     return type->mat[0];
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        return pos3();
    }
    return plans.back();
}

Creature *monster::attack_target()
{
    if( plans.empty() ) {
        return nullptr;
    }

    Creature *target = g->critter_at( move_target() );
    if( target == nullptr || target == this ||
        attitude_to( *target ) == Creature::A_FRIENDLY || !sees(*target) ) {
        return nullptr;
    }

    return target;
}

bool monster::is_fleeing(player &u) const
{
 if (has_effect("run"))
  return true;
 monster_attitude att = attitude(&u);
 return (att == MATT_FLEE ||
         (att == MATT_FOLLOW && rl_dist( pos3(), u.pos3() ) <= 4));
}

Creature::Attitude monster::attitude_to( const Creature &other ) const
{
    const auto m = dynamic_cast<const monster *>( &other );
    const auto p = dynamic_cast<const player *>( &other );
    if( m != nullptr ) {
        if( m == this ) {
            return A_FRIENDLY;
        }

    item result( type->revert_to_itype, calendar::turn );
    const int damfac = std::max( 1, 5 * hp / type->hp ); // 1 ... 5 (or more for some monsters with hp > type->hp)
    result.damage = std::max( 0, 5 - damfac ); // 4 ... 0
    return result;
}

float monster::power_rating() const
{
    float ret = get_size() - 1; // Zed gets 1, cat -1, hulk 3
    ret += has_flag( MF_ELECTRONIC ) ? 2 : 0; // Robots tend to have guns
    // Hostile stuff gets a big boost
    // Neutral moose will still get burned if it comes close
    return ret;
}

void monster::on_dodge( Creature*, int )
{
    // Currently does nothing, later should handle faction relations
}

void monster::on_hit( Creature *source, body_part,
                      int, projectile const* const proj )
{
    if( !is_hallucination() ) {
        type->sp_defense( this, source, proj );
    }

```

### The later fix (38b695ab9f83d2e66a4c980a67ab8bfd7f440419, 0 days later): Fix hallucinations infighting
```
38b695ab9f83d2e66a4c980a67ab8bfd7f440419
2015-07-14
Fix hallucinations infighting



diff --git a/src/monster.cpp b/src/monster.cpp
index 977c7ed76a..f2c35eb317 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -574,11 +574,11 @@ Creature::Attitude monster::attitude_to( const Creature &other ) const
     const auto p = dynamic_cast<const player *>( &other );
     if( m != nullptr ) {
         if( m == this ) {
             return A_FRIENDLY;
         }
-        if( m->is_hallucination() && !is_player() ) {
+        if( m->is_hallucination() && !is_hallucination() && !is_player() ) {
             // Let monsters "trample" hallucinations of friendly monsters
             return A_HOSTILE;
         }
 
         auto faction_att = faction.obj().attitude( m->faction );

```


## base: ef76a5e:iuse.cpp

commit ef76a5e3a15b35d5625ebc8dacfcd6be28e50101 (2012-07-13): Many bugfixes.  Some UI improvements.
file: iuse.cpp

### The change
```
diff --git a/iuse.cpp b/iuse.cpp
index 0b109ba334..bda96cc205 100644
--- a/iuse.cpp
+++ b/iuse.cpp
@@ -732,67 +732,71 @@ void iuse::sew(game *g, player *p, item *it, bool t)
    g->add_msg("You repair your %s, but waste lots of thread.",
               fix->tname().c_str());
    fix->damage--;
    int waste = rng(1, 8);
    if (waste > it->charges)
     it->charges = 0;
    else
     it->charges -= waste;
   } else if (rn <= 16) {
    g->add_msg("You repair your %s!", fix->tname().c_str());
    fix->damage--;
   } else {
    g->add_msg("You repair your %s completely!", fix->tname().c_str());
    fix->damage = 0;
   }
  }
 }
 
 void iuse::scissors(game *g, player *p, item *it, bool t)
 {
  char ch = g->inv("Chop up what?");
  item* cut = &(p->i_at(ch));
  if (cut->type->id == 0) {
   g->add_msg("You do not have that item!");
   return;
  }
  if (cut->type->id == itm_rag) {
   g->add_msg("There's no point in cutting a rag.");
   return;
  }
- if (cut->type->id == itm_string_36) {
+ if (cut->type->id == itm_string_36 || cut->type->id == itm_rope_30) {
   p->moves -= 150;
-  g->add_msg("You cut the string into 6 smaller pieces.");
-  item string(g->itypes[itm_string_6], int(g->turn), g->nextinv);
+  bool is_string = (cut->type->id == itm_string_36);
+  int pieces = (is_string ? 6 : 5);
+  g->add_msg("You cut the %s into %s smaller pieces.",
+             (is_string ? "string" : "rope"), pieces);
+  itype_id piece_id = (is_string ? itm_string_6 : itm_rope_6);
+  item string(g->itypes[piece_id], int(g->turn), g->nextinv);
   p->i_rem(ch);
   bool drop = false;
-  for (int i = 0; i < 6; i++) {
+  for (int i = 0; i < pieces; i++) {
    int iter = 0;
    while (p->has_item(string.invlet)) {
     string.invlet = g->nextinv;
     g->advance_nextinv();
     iter++;
    }
    if (!drop && (iter == 52 || p->volume_carried() >= p->volume_capacity()))
     drop = true;
    if (drop)
     g->m.add_item(p->posx, p->posy, string);
    else
     p->i_add(string);
   }
   return;
  }
  if (!cut->made_of(COTTON)) {
   g->add_msg("You can only slice items made of cotton.");
   return;
  }
  p->moves -= 25 * cut->volume();
  int count = cut->volume();
  if (p->sklevel[sk_tailor] == 0)
   count = rng(0, count);
  else if (p->sklevel[sk_tailor] == 1 && count >= 2)
   count -= rng(0, 2);
  if (dice(3, 3) > p->dex_cur)
   count -= rng(1, 3);
 
  if (count <= 0) {
   g->add_msg("You clumsily cut the %s into useless ribbons.",
@@ -886,61 +890,61 @@ void iuse::hammer(game *g, player *p, item *it, bool t)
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
  default:
   g->add_msg("Hammers can only remove boards from windows and doors.");
   g->add_msg("To board up a window or door, press *");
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
  
 void iuse::light_off(game *g, player *p, item *it, bool t)
 {
  if (it->charges == 0)
-  g->add_msg("The flaslight's batteries are dead.");
+  g->add_msg("The flashlight's batteries are dead.");
  else {
   g->add_msg("You turn the flashlight on.");
   it->make(g->itypes[itm_flashlight_on]);
   it->active = true;
  }
 }
  
 void iuse::light_on(game *g, player *p, item *it, bool t)
 {
  if (t) {	// Normal use
 // Do nothing... game::light_level() handles this
  } else {	// Turning it off
   g->add_msg("The flashlight flicks off.");
   it->make(g->itypes[itm_flashlight]);
   it->active = false;
  }
 }
 
 void iuse::water_purifier(game *g, player *p, item *it, bool t)
 {
  char ch = g->inv("Purify what?");
  if (!p->has_item(ch)) {
   g->add_msg("You do not have that idea!");
   return;
  }
  if (p->i_at(ch).contents.size() == 0) {
   g->add_msg("You can only purify water.");
   return;
  }
  item *pure = &(p->i_at(ch).contents[0]);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  item string(g->itypes[piece_id], int(g->turn), g->nextinv);
  p->i_rem(ch);
  bool drop = false;
  for (int i = 0; i < pieces; i++) {
   int iter = 0;
   while (p->has_item(string.invlet)) {
    string.invlet = g->nextinv;
    g->advance_nextinv();
    iter++;
   }
   if (!drop && (iter == 52 || p->volume_carried() >= p->volume_capacity()))
    drop = true;
   if (drop)
    g->m.add_item(p->posx, p->posy, string);
   else
    p->i_add(string);
  }

 item board(g->itypes[itm_2x4], 0, g->nextinv);
 for (int i = 0; i < boards; i++)
  g->m.add_item(p->posx, p->posy, board);
 g->m.ter(dirx, diry) = newter;
}
 
void iuse::light_off(game *g, player *p, item *it, bool t)
{
 if (it->charges == 0)
  g->add_msg("The flashlight's batteries are dead.");
 else {
  g->add_msg("You turn the flashlight on.");
  it->make(g->itypes[itm_flashlight_on]);
  it->active = true;
 }

```

### The later fix (6ecb46fd55982f57006a2a83afcee1549bf3172f, 1 days later): Fixed a couple bugs in the last update.
```
6ecb46fd55982f57006a2a83afcee1549bf3172f
2012-07-14
Fixed a couple bugs in the last update.



diff --git a/iuse.cpp b/iuse.cpp
index bda96cc205..5c117414fe 100644
--- a/iuse.cpp
+++ b/iuse.cpp
@@ -761,11 +761,11 @@ void iuse::scissors(game *g, player *p, item *it, bool t)
  }
  if (cut->type->id == itm_string_36 || cut->type->id == itm_rope_30) {
   p->moves -= 150;
   bool is_string = (cut->type->id == itm_string_36);
   int pieces = (is_string ? 6 : 5);
-  g->add_msg("You cut the %s into %s smaller pieces.",
+  g->add_msg("You cut the %s into %d smaller pieces.",
              (is_string ? "string" : "rope"), pieces);
   itype_id piece_id = (is_string ? itm_string_6 : itm_rope_6);
   item string(g->itypes[piece_id], int(g->turn), g->nextinv);
   p->i_rem(ch);
   bool drop = false;

```


## base: 0c3c2d8:monster.cpp

commit 0c3c2d8f7e749f628fa146decd22f460cf2f6673 (2015-04-16): "Half-life" vs "Half_life" the source of all evil
file: src/monster.cpp

### The change
```
diff --git a/src/monster.cpp b/src/monster.cpp
index e5bac2b186..38a85b0017 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -156,62 +156,63 @@ void monster::poly(mtype *t)
     morale = type->morale;
     hp = int(hp_percentage * type->hp);
     sp_timeout.clear();
     for( auto &elem : type->sp_freq ) {
         sp_timeout.push_back( elem );
     }
     def_chance = type->def_chance;
     faction = t->default_faction;
 }
 
 void monster::update_check(){
     if (type->upgrade_group == "NULL"){
         return;
     }
     int current_day = calendar::turn.get_turn()/ DAYS(1);
     int upgrade_time = type->upgrade_min * ACTIVE_WORLD_OPTIONS["MONSTER_GROUP_DIFFICULTY"];
     //g->u.add_msg_if_player(m_debug, "Upgrade group: %s ", type->upgrade_group);
     g->u.add_msg_if_player(m_debug, "Current:day: %d", current_day);
     g->u.add_msg_if_player(m_debug, "Upgrade time : %d", upgrade_time);
     g->u.add_msg_if_player(m_debug, "Last loaded: %d", last_loaded);
 
     if (current_day == last_loaded || last_loaded < upgrade_time){
         g->u.add_msg_if_player(m_debug, "Upgrade time less");
         last_loaded = current_day;
         return;
     }
 
     int time_passed = current_day - last_loaded;
     g->u.add_msg_if_player(m_debug, "Time passed: %d", time_passed);
     //radioactive decay function
-    float upgrade_chance = ((1*0.5*exp(type->half_life / time_passed)) + type->base_upgrade_chance) * 100;
-    g->u.add_msg_if_player(m_debug, "Upgrade chance: %f", upgrade_chance);
+    int half_life = type->half_life;
+    float upgrade_chance =100 * pow(0.5 , (half_life / (time_passed)));
+    g->u.add_msg_if_player(m_debug, "Upgrade time: %f", upgrade_chance);
     if (upgrade_chance > rng(0, 100)){
         const auto monsters = MonsterGroupManager::GetMonstersFromGroup(type->upgrade_group);
         const std::string newtype = monsters[rng(0, monsters.size() - 1)];
         poly(GetMType(newtype));
     }
 
     last_loaded = current_day;
 }
 void monster::spawn(int x, int y)
 {
     spawn( x, y, g->get_levz() );
 }
 
 void monster::spawn(const int x, const int y, const int z)
 {
     position.x = x;
     position.y = y;
     zpos = z;
 }
 
 std::string monster::name(unsigned int quantity) const
 {
  if (!type) {
   debugmsg ("monster::name empty type!");
   return std::string();
  }
  if (unique_name != "")
   return string_format("%s: %s",
                        (type->nname(quantity).c_str()), unique_name.c_str());
  return type->nname(quantity);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return setpos( tripoint( p, zpos ), level_change );
}

bool monster::setpos( const tripoint &p, const bool level_change )
{
    if( p == pos3() ) {
        return true;
    }

```

### The later fix (c34758cb72f1d12942c18498b52fd5970aa62bc7, 0 days later): Fixed function again!
```
c34758cb72f1d12942c18498b52fd5970aa62bc7
2015-04-16
Fixed function again!



diff --git a/src/monster.cpp b/src/monster.cpp
index 38a85b0017..3b021798b9 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -181,13 +181,12 @@ void monster::update_check(){
     }
 
     int time_passed = current_day - last_loaded;
     g->u.add_msg_if_player(m_debug, "Time passed: %d", time_passed);
     //radioactive decay function
-    int half_life = type->half_life;
-    float upgrade_chance =100 * pow(0.5 , (half_life / (time_passed)));
-    g->u.add_msg_if_player(m_debug, "Upgrade time: %f", upgrade_chance);
+    float upgrade_chance =100 * (1- pow(0.5 , (time_passed / type->half_life ))) + type->base_upgrade_chance;
+    g->u.add_msg_if_player(m_debug, "Upgrade chance: %f", upgrade_chance);
     if (upgrade_chance > rng(0, 100)){
         const auto monsters = MonsterGroupManager::GetMonstersFromGroup(type->upgrade_group);
         const std::string newtype = monsters[rng(0, monsters.size() - 1)];
         poly(GetMType(newtype));
     }

```


## base: fd30516:construction.cpp

commit fd30516993752d83d2db07f36e410e07fc41e737 (2014-03-09): Made it so the construction menu obeys the scrolling option set by the user.
file: src/construction.cpp

### The change
```
diff --git a/src/construction.cpp b/src/construction.cpp
index 9bf364b44c..eb37a1fae8 100644
--- a/src/construction.cpp
+++ b/src/construction.cpp
@@ -89,78 +89,97 @@ void construction_menu()
 
     if(available.empty()) {
         popup(_("You can not construct anything here."));
         return;
     }
 
     int iMaxY = TERMY;
     if (available.size() + 2 < iMaxY) {
         iMaxY = available.size() + 2;
     }
     if (iMaxY < FULL_SCREEN_HEIGHT) {
         iMaxY = FULL_SCREEN_HEIGHT;
     }
 
     WINDOW *w_con = newwin( iMaxY, FULL_SCREEN_WIDTH, (TERMY > iMaxY) ? (TERMY - iMaxY) / 2 : 0,
                             (TERMX > FULL_SCREEN_WIDTH) ? (TERMX - FULL_SCREEN_WIDTH) / 2 : 0 );
     draw_border(w_con);
     mvwprintz(w_con, 0, 8, c_ltred, _(" Construction "));
 
     mvwputch(w_con,  0, 30, c_ltgray, LINE_OXXX);
     mvwputch(w_con, iMaxY - 1, 30, c_ltgray, LINE_XXOX);
     for( int i = 1; i < iMaxY - 1; ++i ) {
         mvwputch(w_con, i, 30, c_ltgray, LINE_XOXO);
     }
 
     wrefresh(w_con);
 
     bool update_info = true;
     int select = 0;
     int chosen = 0;
+    int offset = 0;
     long ch;
     bool exit = false;
 
     inventory total_inv = g->crafting_inventory(&(g->u));
 
     do {
         // Erase existing list of constructions
         for( int i = 1; i < iMaxY - 1; i++ ) {
             for( int j = 1; j < 30; j++ ) {
                 mvwputch(w_con, i, j, c_black, ' ');
             }
         }
         // Determine where in the master list to start printing
-        //int offset = select - 11;
+        if( OPTIONS["MENU_SCROLL"] ) {
+            if (available.size() > iMaxY) {
+                offset = select - (iMaxY - 1) / 2;
+
+                if (offset < 0) {
+                    offset = 0;
+                } else if (offset + iMaxY -2   > available.size()) {
+                    offset = available.size() - iMaxY + 2;
+                }
+             }
+        } else {
+            if( select < offset ) {
+                offset = select;
+            } else if( select >= offset + iMaxY -2 ) {
+                offset = 1 + select - iMaxY + 2;
+            }
+        }
+        
+        /*//int offset = select - 11;
         int offset = 0;
         if (select >= iMaxY - 2) {
             offset = select - iMaxY + 3;
-        }
+        }*/
         // Print the constructions between offset and max (or how many will fit)
         for (int i = 0; i < iMaxY - 2 && (i + offset) < available.size(); i++) {
             int current = i + offset;
             nc_color col = ( player_can_build(g->u, total_inv, available[current]) &&
                              can_construct( available[current] ) ) ? c_white : c_dkgray;
             if (current == select) {
                 col = hilite(col);
             }
             // print construction name with limited length.
             // limit(28) = 30(column len) - 2(letter + ' ').
             // If we run out of hotkeys, just stop assigning them.
             mvwprintz(w_con, 1 + i, 1, col, "%c %s", (current < hotkeys.size()) ? hotkeys[current] : ' ',
                       utf8_substr(available[current].c_str(), 0, 27).c_str());
         }
 
         if (update_info) {
             update_info = false;
             std::string current_desc = available[select];
             // Clear out lines for tools & materials
             for (int i = 1; i < iMaxY - 1; i++) {
                 for (int j = 31; j < 79; j++) {
                     mvwputch(w_con, i, j, c_black, ' ');
                 }
             }
 
             // Print instructions for toggling recipe hiding.
             mvwprintz(w_con, 1, 31, c_white, "%s", _("Press ';' to toggle unavailable constructions."));
 
             // Print consruction name
             mvwprintz(w_con, 2, 31, c_white, "%s", current_desc.c_str());


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void construction_menu()
{
    static bool hide_unconstructable = false;
    // only display constructions the player can theoretically perform
    std::vector<std::string> available;
    load_available_constructions( available, hide_unconstructable );

    if(available.empty()) {
        popup(_("You can not construct anything here."));
        return;
    }

    int iMaxY = TERMY;
    if (available.size() + 2 < iMaxY) {
        iMaxY = available.size() + 2;
    }
    if (iMaxY < FULL_SCREEN_HEIGHT) {
        iMaxY = FULL_SCREEN_HEIGHT;
    }

    WINDOW *w_con = newwin( iMaxY, FULL_SCREEN_WIDTH, (TERMY > iMaxY) ? (TERMY - iMaxY) / 2 : 0,
                            (TERMX > FULL_SCREEN_WIDTH) ? (TERMX - FULL_SCREEN_WIDTH) / 2 : 0 );
    draw_border(w_con);
    mvwprintz(w_con, 0, 8, c_ltred, _(" Construction "));

    mvwputch(w_con,  0, 30, c_ltgray, LINE_OXXX);
    mvwputch(w_con, iMaxY - 1, 30, c_ltgray, LINE_XXOX);
    for( int i = 1; i < iMaxY - 1; ++i ) {
        mvwputch(w_con, i, 30, c_ltgray, LINE_XOXO);
    }

    wrefresh(w_con);

    bool update_info = true;
    int select = 0;
    int chosen = 0;
    int offset = 0;
    long ch;
    bool exit = false;

    inventory total_inv = g->crafting_inventory(&(g->u));

    do {
        // Erase existing list of constructions
        for( int i = 1; i < iMaxY - 1; i++ ) {
            for( int j = 1; j < 30; j++ ) {
                mvwputch(w_con, i, j, c_black, ' ');
            }
        }
        // Determine where in the master list to start printing
        if( OPTIONS["MENU_SCROLL"] ) {
            if (available.size() > iMaxY) {
                offset = select - (iMaxY - 1) / 2;

                if (offset < 0) {
                    offset = 0;
                } else if (offset + iMaxY -2   > available.size()) {
                    offset = available.size() - iMaxY + 2;
                }
             }
        } else {
            if( select < offset ) {
                offset = select;
            } else if( select >= offset + iMaxY -2 ) {
                offset = 1 + select - iMaxY + 2;
            }
        }
        
        /*//int offset = select - 11;
        int offset = 0;
        if (select >= iMaxY - 2) {
            offset = select - iMaxY + 3;
        }*/
        // Print the constructions between offset and max (or how many will fit)
        for (int i = 0; i < iMaxY - 2 && (i + offset) < available.size(); i++) {
            int current = i + offset;
            nc_color col = ( player_can_build(g->u, total_inv, available[current]) &&
                             can_construct( available[current] ) ) ? c_white : c_dkgray;
            if (current == select) {
                col = hilite(col);
            }
            // print construction name with limited length.
            // limit(28) = 30(column len) - 2(letter + ' ').
            // If we run out of hotkeys, just stop assigning them.
            mvwprintz(w_con, 1 + i, 1, col, "%c %s", (current < hotkeys.size()) ? hotkeys[current] : ' ',
                      utf8_substr(available[current].c_str(), 0, 27).c_str());
        }

        if (update_info) {
            update_info = false;
            std::string current_desc = available[select];
            // Clear out lines for tools & materials
            for (int i = 1; i < iMaxY - 1; i++) {
                for (int j = 31; j < 79; j++) {
                    mvwputch(w_con, i, j, c_black, ' ');
                }
            }

            // Print instructions for toggling recipe hiding.
            mvwprintz(w_con, 1, 31, c_white, "%s", _("Press ';' to toggle unavailable constructions."));

            // Print consruction name
            mvwprintz(w_con, 2, 31, c_white, "%s", current_desc.c_str());

            // Print stages and their requirement
            int posx = 33, posy = 2;
            std::vector<construction *> options = constructions_by_desc(current_desc);
            for( unsigned i = 0; i < options.size(); ++i) {
                construction *current_con = options[i];
                if( hide_unconstructable && !can_construct(current_con) ) {
                    continue;
                }
                nc_color color_stage = c_white;

                // display required skill and difficulty
                int pskill = g->u.skillLevel(current_con->skill);
                int diff = (current_con->difficulty > 0) ? current_con->difficulty : 0;
                posy++;
                mvwprintz(w_con, posy, 31, c_white,
                          _("Skill: %s"), Skill::skill(current_con->skill)->name().c_str());
                posy++;
                mvwprintz(w_con, posy, 31, (pskill >= diff ? c_white : c_red),
                          _("Difficulty: %d"), diff);
                // display required terrain
                if (current_con->pre_terrain != "") {
                    posy++;
                    if (current_con->pre_is_furniture) {
                        mvwprintz(w_con, posy, 31, color_stage, _("Replaces: %s"),
                                  furnmap[current_con->pre_terrain].name.c_str());
                    } else {
                        mvwprintz(w_con, posy, 31, color_stage, _("Replaces: %s"),
                                  termap[current_con->pre_terrain].name.c_str());
                    }
                }
                // display result
                if (current_con->post_terrain != "") {
                    posy++;
                    if (current_con->post_is_furniture) {
                        mvwprintz(w_con, posy, 31, color_stage, _("Result: %s"),
                                  furnmap[current_con->post_terrain].name.c_str());
                    } else {
                        mvwprintz(w_con, posy, 31, color_stage, _("Result: %s"),
                                  termap[current_con->post_terrain].name.c_str());
                    }
                }
                // display time needed
                posy++;
                mvwprintz(w_con, posy, 31, color_stage, _("Time: %1d minutes"), current_con->time);
                // Print tools
                std::vector<bool> has_tool;
                posy++;
                posx = 33;
                for (int i = 0; i < current_con->tools.size(); i++) {
                    has_tool.push_back(false);
                    mvwprintz(w_con, posy, posx - 2, c_white, ">");
                    for (unsigned j = 0; j < current_con->tools[i].size(); j++) {
                        itype_id tool = current_con->tools[i][j].type;
                        nc_color col = c_red;
                        if (total_inv.has_tools(tool, 1)) {
                            has_tool[i] = true;
                            col = c_green;
                        }
                        int length = utf8_width(item_controller->find_template(tool)->name.c_str());
                        if( posx + length > FULL_SCREEN_WIDTH - 1 ) {
                            posy++;
                            posx = 33;
                        }
                        mvwprintz(w_con, posy, posx, col,
                                  item_controller->find_template(tool)->name.c_str());
                        posx += length + 1; // + 1 for an empty space
                        if (j < current_con->tools[i].size() - 1) { // "OR" if there's more
                            if (posx > FULL_SCREEN_WIDTH - 3) {
                                posy++;
                                posx = 33;
                            }
                            mvwprintz(w_con, posy, posx, c_white, _("OR"));
                            posx += utf8_width(_("OR")) + 1;
                        }
                    }
                    posy ++;
                    posx = 33;
                }
                // Print components
                posx = 33;
                std::vector<bool> has_component;
                for( size_t i = 0; i < current_con->components.size(); ++i ) {
                    has_component.push_back(false);
                    mvwprintz(w_con, posy, posx - 2, c_white, ">");
                    for( unsigned j = 0; j < current_con->components[i].size(); j++ ) {
                        nc_color col = c_red;
                        component comp = current_con->components[i][j];
                        if( ( item_controller->find_template(comp.type)->is_ammo() &&
                              total_inv.has_charges(comp.type, comp.count)) ||
                            (!item_controller->find_template(comp.type)->is_ammo() &&
                             total_inv.has_components(comp.type, comp.count)) ) {
                            has_component[i] = true;
                            col = c_green;
                        }
                        int length = utf8_width(item_controller->find_template(comp.type)->name.c_str());
                        if (posx + length > FULL_SCREEN_WIDTH - 1) {
                            posy++;
                            posx = 33;
                        }
                        mvwprintz(w_con, posy, posx, col, "%s x%d",
                                  item_controller->find_template(comp.type)->name.c_str(), comp.count);
                        posx += length + 3; // + 2 for " x", + 1 for an empty space
                        // Add more space for the length of the count
                        if (comp.count < 10) {
                            posx++;
                        } else if (comp.count < 100) {
                            posx += 2;
                        } else {
                            posx += 3;
                        }

                        if (j < current_con->components[i].size() - 1) { // "OR" if there's more
                            if (posx > FULL_SCREEN_WIDTH - 3) {
                                posy++;
                                posx = 33;
                            }
                            mvwprintz(w_con, posy, posx, c_white, _("OR"));
                            posx += utf8_width(_("OR")) + 1;
                        }
                    }
                    posy ++;
                    posx = 33;
                }
            }
        } // Finished updating

        //Draw Scrollbar.
        //Doing it here lets us refresh the entire window all at once.
        draw_scrollbar(w_con, select, iMaxY - 2, available.size(), 1);

        ch = getch();
        switch (ch) {
        case KEY_DOWN:
            update_info = true;
            if (select < available.size() - 1) {
                select++;
            } else {
                select = 0;
            }
            break;
        case KEY_UP:
            update_info = true;
            if (select > 0) {
                select--;
            } else {
                select = available.size() - 1;
            }
            break;
        case ' ':
        case KEY_ESCAPE:
        case 'q':
        case 'Q':
            exit = true;
            break;
        case ';':
            update_info = true;
            hide_unconstructable = !hide_unconstructable;
            load_available_constructions( available, hide_unconstructable );
            break;
        case '\n':
        default:
            if (ch == '\n') {
                chosen = select;
            } else {
                // Get the index corresponding to the key pressed.
                chosen = hotkeys.find_first_of( ch );
                if( chosen == std::string::npos ) {
                    break;
                }
            }
            if (chosen < available.size()) {
                if (player_can_build(g->u, total_inv, available[chosen])) {
                    place_construction(available[chosen]);
                    exit = true;
                } else {
                    popup(_("You can't build that!"));
                    select = chosen;
                    for (int i = 1; i < iMaxY - 1; i++) {
                        mvwputch(w_con, i, 30, c_ltgray, LINE_XOXO);
                    }
                    update_info = true;
                }
            }
            break;
        }
    } while (!exit);

    for (int i = iMaxY - FULL_SCREEN_HEIGHT; i <= iMaxY; ++i) {
        for (int j = TERRAIN_WINDOW_WIDTH; j <= FULL_SCREEN_WIDTH; ++j) {
            mvwputch(w_con, i, j, c_black, ' ');
        }
    }

    wrefresh(w_con);
    g->refresh_all();
}

```

### The later fix (bca12353a3db258074b3d314b4dcecd0c36afc34, 178 days later): Fix display bug in menues/listings:
```
bca12353a3db258074b3d314b4dcecd0c36afc34
2014-09-03
Fix display bug in menues/listings:

Use function calcStartPos to calculate the display offset (first line of the menu to be printed).
It incorporates the option MENU_SCROLL and does the actual calculation correctly, the calculation in construction.cpp was missing the offset=0 case.


diff --git a/src/construction.cpp b/src/construction.cpp
index 62dac70486..8ac36c71be 100644
--- a/src/construction.cpp
+++ b/src/construction.cpp
@@ -211,27 +211,11 @@ void construction_menu()
             for( int j = 1; j < 30; j++ ) {
                 mvwputch(w_con, i, j, c_black, ' ');
             }
         }
         // Determine where in the master list to start printing
-        if( OPTIONS["MENU_SCROLL"] ) {
-            if ((int)constructs.size() > iMaxY) {
-                offset = select - (iMaxY - 1) / 2;
-
-                if (offset < 0) {
-                    offset = 0;
-                } else if (offset + iMaxY -2 > (int)constructs.size()) {
-                    offset = constructs.size() - iMaxY + 4;
-                }
-             }
-        } else {
-            if( select < offset ) {
-                offset = select;
-            } else if( select >= offset + iMaxY - 4 ) {
-                offset = 1 + select - iMaxY + 4;
-            }
-        }
+        calcStartPos( offset, select, iMaxY - 4, constructs.size() );
         // Print the constructions between offset and max (or how many will fit)
         for (size_t i = 0; (int)i < iMaxY - 4 && (i + offset) < constructs.size(); i++) {
             int current = i + offset;
             nc_color col = ( player_can_build(g->u, total_inv, constructs[current]) &&
                              can_construct( constructs[current] ) ) ? c_white : c_dkgray;

```


## base: 5b39999:trapdef.cpp

commit 5b3999963f69daba7d1cb9b94d07683c22f2b390 (2013-03-30): Changed itypes to use a map instead of a hash, as well as some required changes elsewhere, like in bionics, to make that work.
file: trapdef.cpp

### The change
```
diff --git a/trapdef.cpp b/trapdef.cpp
index 1918fa173d..70c4eb27e6 100644
--- a/trapdef.cpp
+++ b/trapdef.cpp
@@ -1,172 +1,241 @@
+#include <vector>
 #include "game.h"
 
 void game::init_traps()
 {
- int id = -1;
-#define TRAP(name, sym, color, visibility, avoidance, difficulty, action, ...) \
-id++;\
-traps.push_back(new trap(id, sym, color, name, visibility, avoidance,\
-                    difficulty, action, __VA_ARGS__));
- TRAP("none", '?', c_white, 20, 0, 0, &trapfunc::none, &trapfuncm::none,
-      NULL);
-
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("bubblewrap",		'_',	c_ltcyan,	 0,  8,  0,
-	&trapfunc::bubble,	&trapfuncm::bubble,
-	itm_bubblewrap, NULL);
-//      Name                    Symbol  Colour          Vis Avd Diff
- TRAP("cot",                    '#',    c_green,         0,  0,  0,
-        &trapfunc::none,         &trapfuncm::cot,
-        itm_cot, NULL);
-
-//      Name                    Symbol  Colour          Vis Avd Diff
- TRAP("brazier",                '#',    c_red,           0,  0,  0,
-        &trapfunc::none,         &trapfuncm::none,
-        itm_brazier, NULL);
-
-//      Name                    Symbol  Colour          Vis Avd Diff
- TRAP("roll mat",               '#',    c_blue,          0,  0,  0,
-        &trapfunc::none,     &trapfuncm::none,
-        itm_rollmat, NULL);
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("bear trap",		'^',	c_blue,		 2,  7,  3,
-	&trapfunc::beartrap,	&trapfuncm::beartrap,
-	itm_beartrap, NULL);
-
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("buried bear trap",	'^',	c_blue,		 9,  8,  4,
-	&trapfunc::beartrap,	&trapfuncm::beartrap,
-	itm_beartrap, NULL);
-
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("rabbit snare",		'\\',	c_brown,	 5, 10,  2,
-	&trapfunc::snare,	&trapfuncm::snare,
-	itm_stick, itm_string_36, NULL);
-
- TRAP("spiked board",		'_',	c_ltgray,	 1,  6,  0,
-	&trapfunc::board,	&trapfuncm::board,
-	itm_board_trap, NULL);
-
- TRAP("tripwire",		'^',	c_ltred,	 6,  4,  3,
-	&trapfunc::tripwire,	&trapfuncm::tripwire,
-	itm_string_36, NULL);
-
- TRAP("crossbow trap",		'^',	c_green,	 5,  4,  5,
-	&trapfunc::crossbow,	&trapfuncm::crossbow,
-	itm_string_36, itm_crossbow, NULL);
-
- TRAP("shotgun trap",		'^',	c_red,		 4,  5,  6,// 2 shots
-	&trapfunc::shotgun,	&trapfuncm::shotgun,
-	itm_string_36, itm_shotgun_sawn, NULL);
-
- TRAP("shotgun trap",		'^',	c_red,		 4,  5,  6,// 1 shot
-	&trapfunc::shotgun,	&trapfuncm::shotgun,
-	itm_string_36, itm_shotgun_sawn, NULL);
-
- TRAP("spinning blade engine",	'_',	c_ltred,	 0,  0,  2,
-	&trapfunc::none,	&trapfuncm::none,
-	itm_motor, itm_machete, itm_machete, NULL);
-
- TRAP("spinning blade",		'\\',	c_cyan,		 0,  4, 99,
-	&trapfunc::blade,	&trapfuncm::blade,
-	NULL);
-
- TRAP("light snare trap", '^', c_brown, 5, 10, 2,
- 	&trapfunc::snare_light, &trapfuncm::snare_light,
- 	itm_light_snare_kit, NULL);
-
- TRAP("heavy snare trap", '^', c_brown, 3, 10, 4,
- 	&trapfunc::snare_heavy, &trapfuncm::snare_heavy,
- 	itm_heavy_snare_kit, NULL);
-
-//	Name			    Symbol	Color		Vis Avd Diff
- TRAP("land mine",		'^',	c_red,	     1, 14, 10,
-	&trapfunc::landmine,	&trapfuncm::landmine,
-	itm_landmine, NULL);
-
-//	Name			          Symbol	Color		Vis Avd Diff
- TRAP("buried land mine",		'_',	c_red,		10, 14, 10,
-	&trapfunc::landmine,	&trapfuncm::landmine,
-	itm_landmine, NULL);
-
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("teleport pad",		'_',	c_magenta,	 0, 15, 20,
-	&trapfunc::telepad,	&trapfuncm::telepad,
-	itm_null, NULL);
-
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("goo pit",		'_',	c_dkgray,	 0, 15, 15,
-	&trapfunc::goo,		&trapfuncm::goo,
-	itm_null, NULL);
-
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("dissector",		'7',	c_cyan,		 2, 20, 99,
-	&trapfunc::dissector,	&trapfuncm::dissector,
-	itm_null, NULL);
-
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("sinkhole",		'_',	c_brown,	10, 14, 99,
-	&trapfunc::sinkhole,	&trapfuncm::sinkhole,
-	itm_null, NULL);
-
- TRAP("pit",			'0',	c_brown,	 0,  8, 99,
-	&trapfunc::pit,		&trapfuncm::pit,
-	itm_null, NULL);
-
- TRAP("spiked pit",		'0',	c_blue,		 0,  8, 99,
-	&trapfunc::pit_spikes,	&trapfuncm::pit_spikes,
-	itm_null, NULL);
-
- TRAP("lava",			'~',	c_red,		 0, 99, 99,
-	&trapfunc::lava,	&trapfuncm::lava,
-	itm_null, NULL);
-
+int id = -1;
+// Arguments for new trap (in order):
+// id, Trap_Key, Name, Symbol, Color, Visibility, Avoidance, 
+// Difficulty, Action on Player, Action on Monster, Keys for Items to be dropped
+id++;
+std::vector<std::string> keys;
+traps.push_back(new trap(id, "NONE", "none", c_white, '?',  20, 0, 
+    0, &trapfunc::none, &trapfuncm::none, keys));;
+
+keys.clear();
+id++;
+keys.push_back("bubblewrap");
+traps.push_back(new trap(id, "BUBBLEWRAP", "bubblewrap", c_ltcyan, '_',  0, 8, 
+    0, &trapfunc::bubble, &trapfuncm::bubble, keys));;
+
+keys.clear();
+id++;
+keys.push_back("cot");
+traps.push_back(new trap(id, "COT", "cot", c_green, '#',  0, 0, 
+    0, &trapfunc::none, &trapfuncm::cot, keys));;
+
+keys.clear();
+id++;
+keys.push_back("brazier");
+traps.push_back(new trap(id, "BRAZIER", "brazier", c_red, '#',  0, 0, 
+    0, &trapfunc::none, &trapfuncm::none, keys));;
+
+keys.clear();
+id++;
+keys.push_back("roll_mat");
+traps.push_back(new trap(id, "ROLLMAT", "roll mat", c_blue, '#',  0, 0, 
+    0, &trapfunc::none, &trapfuncm::none, keys));;
+
+keys.clear();
+id++;
+keys.push_back("beartrap");
+traps.push_back(new trap(id, "BEARTRAP", "bear trap", c_blue, '^',  2, 7, 
+    3, &trapfunc::beartrap, &trapfuncm::beartrap, keys));;
+
+keys.clear();
+id++;
+keys.push_back("beartrap");
+traps.push_back(new trap(id, "BEARTRAP_BURIED", "buried bear trap", c_blue, '^',  9, 8, 
+    4, &trapfunc::beartrap, &trapfuncm::beartrap, keys));;
+
+// Name Symbol Color Vis Avd Diff
+
+keys.clear();
+id++;
+keys.push_back("stick");
+keys.push_back("string_36");
+traps.push_back(new trap(id, "SNARE", "rabbit snare", c_brown, '\\', 5, 10, 
+    2, &trapfunc::snare, &trapfuncm::snare, keys));;
+
+keys.clear();
+id++;
+keys.push_back("board_trap");
+traps.push_back(new trap(id, "NAILBOARD", "spiked board", c_ltgray, '_',  1, 6, 
+    0, &trapfunc::board, &trapfuncm::board, keys));;
+
+keys.clear();
+id++;
+keys.push_back("string_36");
+traps.push_back(new trap(id, "TRIPWIRE", "tripwire", c_ltred, '^',  6, 4, 
+    3, &trapfunc::tripwire, &trapfuncm::tripwire, keys));;
+
+keys.clear();
+id++;
+keys.push_back("string_36");
+keys.push_back("crossbow");
+traps.push_back(new trap(id, "CROSSBOW_TRAP", "crossbow trap", c_green, '^',  5, 4, 
+    5, &trapfunc::crossbow, &trapfuncm::crossbow, keys));;
+
+keys.clear();
+id++;
+keys.push_back("string_36");
+keys.push_back("shotgun_sawn");
+traps.push_back(new trap(id, "SHOTGUN_2", "shotgun trap", c_red, '^',  4, 5, 
+    6, &trapfunc::shotgun, &trapfuncm::shotgun, keys));;
+
+keys.clear();
+id++;
+keys.push_back("string_36");
+keys.push_back("shotgun_sawn");
+traps.push_back(new trap(id, "SHOTGUN_1", "shotgun trap", c_red, '^',  4, 5, 
+    6, &trapfunc::shotgun, &trapfuncm::shotgun, keys));;
+
+keys.clear();
+id++;
+keys.push_back("motor");
+keys.push_back("machete");
+keys.push_back("machete");
+traps.push_back(new trap(id, "ENGINE", "spinning blade engine", c_ltred, '_',  0, 0, 
+    2, &trapfunc::none, &trapfuncm::none, keys));;
+
+keys.clear();
+id++;
+keys.push_back("roll_mat");
+traps.push_back(new trap(id, "BLADE", "spinning blade", c_cyan, '\\', 0, 4, 
+    99, &trapfunc::blade, &trapfuncm::blade, keys));;
+
+keys.clear();
+id++;
+keys.push_back("light_snare_kit");
+traps.push_back(new trap(id, "LIGHT_SNARE", "light snare trap", c_brown, '^', 5, 10,
+    2, &trapfunc::snare_light, &trapfuncm::snare_light, keys));
+
+
+keys.clear();
+id++;
+keys.push_back("heavy_snare_kit");
+traps.push_back(new trap(id, "HEAVY_SNARE", "heavy snare trap", c_brown, '^', 3, 10,
+    4, &trapfunc::snare_heavy, &trapfuncm::snare_heavy, keys));
+
+keys.clear();
+id++;
+keys.push_back("landmine");
+traps.push_back(new trap(id, "LANDMINE", "land mine", c_red, '^',  1, 14, 
+    10, &trapfunc::landmine, &trapfuncm::landmine, keys));;
+
+keys.clear();
+id++;
+keys.push_back("landmine");
+traps.push_back(new trap(id, "LANDMINE_BURIED", "buried land mine", c_red, '_',  10, 14, 
+    10, &trapfunc::landmine, &trapfuncm::landmine, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null"); //WHY????? Why does this drop a null? T_T
+traps.push_back(new trap(id, "TELEPAD", "teleport pad", c_magenta, '_',  0, 15, 
+    20, &trapfunc::telepad, &trapfuncm::telepad, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null"); //Still why????
+traps.push_back(new trap(id, "GOO", "goo pit", c_dkgray, '_',  0, 15, 
+    15, &trapfunc::goo, &trapfuncm::goo, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null"); //Whatever, I don't even care.
+traps.push_back(new trap(id, "DISSECTOR", "dissector", c_cyan, '7',  2, 20, 
+    99, &trapfunc::dissector, &trapfuncm::dissector, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null"); //...
+traps.push_back(new trap(id, "SINKHOLE", "sinkhole", c_brown, '_',  10, 14, 
+    99, &trapfunc::sinkhole, &trapfuncm::sinkhole, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null"); //T_T
+traps.push_back(new trap(id, "PIT", "pit", c_brown, '0',  0, 8, 
+    99, &trapfunc::pit, &trapfuncm::pit, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null"); //o_o
+traps.push_back(new trap(id, "SPIKE_PIT", "spiked pit", c_blue, '0',  0, 8, 
+    99, &trapfunc::pit_spikes, &trapfuncm::pit_spikes, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null");
+traps.push_back(new trap(id, "", "lava", c_red, '~',  0, 99, 
+    99, &trapfunc::lava, &trapfuncm::lava, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null");
 // The '%' symbol makes the portal cycle through ~*0&
-//	Name			Symbol	Color		Vis Avd Diff
- TRAP("shimmering portal",	'%',	c_magenta,	 0, 30, 99,
-	&trapfunc::portal,	&trapfuncm::portal,
-	itm_null, NULL);
-
- TRAP("ledge",			' ',	c_black,	 0, 99, 99,
-	&trapfunc::ledge,	&trapfuncm::ledge,
-	itm_null, NULL);
-
- TRAP("boobytrap",		'^',	c_ltcyan,	 5,  4,  7,
- 	&trapfunc::boobytrap,	&trapfuncm::boobytrap,
- 	itm_null, NULL);
-
- TRAP("raised tile",		'^',	c_ltgray,	 9, 20, 99,
-	&trapfunc::temple_flood,&trapfuncm::none,
-	itm_null, NULL);
-
+traps.push_back(new trap(id, "", "shimmering portal", c_magenta, '%',  0, 30, 
+    99, &trapfunc::portal, &trapfuncm::portal, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null");
+traps.push_back(new trap(id, "", "ledge", c_black, ' ',  0, 99, 
+    99, &trapfunc::ledge, &trapfuncm::ledge, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null");
+traps.push_back(new trap(id, "", "boobytrap", c_ltcyan, '^',  5, 4, 
+    7, &trapfunc::boobytrap, &trapfuncm::boobytrap, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null");
+traps.push_back(new trap(id, "", "raised tile", c_ltgray, '^',  9, 20, 
+    99, &trapfunc::temple_flood,&trapfuncm::none, keys));;
+
+keys.clear();
+id++;
+keys.push_back("null");
 // Toggles through states of RGB walls
- TRAP("",			'^',	c_white,	99, 99, 99,
-	&trapfunc::temple_toggle,	&trapfuncm::none,
-	itm_null, NULL);
+traps.push_back(new trap(id, "", "", c_white, '^',  99, 99, 
+    99, &trapfunc::temple_toggle, &trapfuncm::none, keys));;
 
+keys.clear();
+id++;
+keys.push_back("null");
 // Glow attack
- TRAP("",			'^',	c_white,	99, 99, 99,
-	&trapfunc::glow,	&trapfuncm::glow,
-	itm_null, NULL);
+traps.push_back(new trap(id, "", "", c_white, '^',  99, 99, 
+    99, &trapfunc::glow, &trapfuncm::glow, keys));;
 
+keys.clear();
+id++;
+keys.push_back("null");
 // Hum attack
- TRAP("",			'^',	c_white,	99, 99, 99,
-	&trapfunc::hum,		&trapfuncm::hum,
-	itm_null, NULL);
+traps.push_back(new trap(id, "", "", c_white, '^',  99, 99, 
+    99, &trapfunc::hum, &trapfuncm::hum, keys));;
 
+keys.clear();
+id++;
+keys.push_back("null");
 // Shadow spawn
- TRAP("",			'^',	c_white,	99, 99, 99,
-	&trapfunc::shadow,	&trapfuncm::none,
-	itm_null, NULL);
+traps.push_back(new trap(id, "", "", c_white, '^',  99, 99, 
+    99, &trapfunc::shadow, &trapfuncm::none, keys));;
 
+keys.clear();
+id++;
+keys.push_back("null");
 // Drain attack
- TRAP("",			'^',	c_white,	99, 99, 99,
-	&trapfunc::drain,	&trapfuncm::drain,
-	itm_null, NULL);
+traps.push_back(new trap(id, "", "", c_white, '^',  99, 99, 
+    99, &trapfunc::drain, &trapfuncm::drain, keys));;
 
+keys.clear();
+id++;
+keys.push_back("null");
 // Snake spawn / hisssss
- TRAP("",			'^',	c_white,	99, 99, 99,
-	&trapfunc::snake,	&trapfuncm::snake,
-	itm_null, NULL);
+traps.push_back(new trap(id, "", "", c_white, '^',  99, 99, 
+    99, &trapfunc::snake, &trapfuncm::snake, keys));;
 
 }

```

### The later fix (73864981c7c0329f156ac0bb544f6fdd790f8c91, 3 days later): Fix rollmat crash, blade trap blade drops, added Brazier to benign list. Closes #331
```
73864981c7c0329f156ac0bb544f6fdd790f8c91
2013-04-02
Fix rollmat crash, blade trap blade drops, added Brazier to benign list. Closes #331



diff --git a/trapdef.cpp b/trapdef.cpp
index 8a14cdbd60..f66c255d34 100644
--- a/trapdef.cpp
+++ b/trapdef.cpp
@@ -91,12 +91,12 @@ traps.push_back(new trap(id, "SHOTGUN_1", "shotgun trap", c_red, '^',  4, 5,
     6, &trapfunc::shotgun, &trapfuncm::shotgun, keys));;
 
 keys.clear();
 id++;
 keys.push_back("motor");
-keys.push_back("machete");
-keys.push_back("machete");
+keys.push_back("blade");
+keys.push_back("blade");
 traps.push_back(new trap(id, "ENGINE", "spinning blade engine", c_ltred, '_',  0, 0,
     2, &trapfunc::none, &trapfuncm::none, keys));;
 
 keys.clear();
 id++;

```


## base: f089b65:character.cpp

commit f089b6503861227cb100b4b4c38f524201c30994 (2025-09-12): Initial implementation of wounds (#82525)
file: src/character.cpp

### The change
```
diff --git a/src/character.cpp b/src/character.cpp
index 8d15f8d39e..7db6bee8c1 100644
--- a/src/character.cpp
+++ b/src/character.cpp
@@ -86,74 +86,75 @@
 #include "monster.h"
 #include "morale.h"
 #include "move_mode.h"
 #include "mtype.h"
 #include "mutation.h"
 #include "npc.h"
 #include "omdata.h"
 #include "options.h"
 #include "output.h"
 #include "overlay_ordering.h"
 #include "overmap_types.h"
 #include "overmap_ui.h"
 #include "overmapbuffer.h"
 #include "pathfinding.h"
 #include "profession.h"
 #include "proficiency.h"
 #include "recipe_dictionary.h"
 #include "requirements.h"
 #include "ret_val.h"
 #include "rng.h"
 #include "scent_map.h"
 #include "skill.h"
 #include "sounds.h"
 #include "stomach.h"
 #include "string_formatter.h"
 #include "submap.h"  // IWYU pragma: keep
 #include "text_snippets.h"
 #include "translation.h"
 #include "translations.h"
 #include "trap.h"
-#include "uilist.h"
 #include "ui_manager.h"
+#include "uilist.h"
 #include "uistate.h"
 #include "units.h"
 #include "value_ptr.h"
 #include "veh_type.h"
 #include "vehicle.h"
 #include "vehicle_selector.h"
 #include "viewer.h"
 #include "vitamin.h"
 #include "vpart_position.h"
 #include "vpart_range.h"
 #include "weather.h"
 #include "weather_type.h"
+#include "wound.h"
 
 class activity_actor;
 
 static const activity_id ACT_AUTODRIVE( "ACT_AUTODRIVE" );
 static const activity_id ACT_CONSUME_DRINK_MENU( "ACT_CONSUME_DRINK_MENU" );
 static const activity_id ACT_CONSUME_FOOD_MENU( "ACT_CONSUME_FOOD_MENU" );
 static const activity_id ACT_CONSUME_MEDS_MENU( "ACT_CONSUME_MEDS_MENU" );
 static const activity_id ACT_EAT_MENU( "ACT_EAT_MENU" );
 static const activity_id ACT_FISH( "ACT_FISH" );
 static const activity_id ACT_GAME( "ACT_GAME" );
 static const activity_id ACT_HAND_CRANK( "ACT_HAND_CRANK" );
 static const activity_id ACT_HEATING( "ACT_HEATING" );
 static const activity_id ACT_MEDITATE( "ACT_MEDITATE" );
 static const activity_id ACT_MEND_ITEM( "ACT_MEND_ITEM" );
 static const activity_id ACT_MOVE_ITEMS( "ACT_MOVE_ITEMS" );
 static const activity_id ACT_OPERATION( "ACT_OPERATION" );
 static const activity_id ACT_READ( "ACT_READ" );
 static const activity_id ACT_SOCIALIZE( "ACT_SOCIALIZE" );
 static const activity_id ACT_STUDY_SPELL( "ACT_STUDY_SPELL" );
 static const activity_id ACT_TOOLMOD_ADD( "ACT_TOOLMOD_ADD" );
 static const activity_id ACT_TRAVELLING( "ACT_TRAVELLING" );
 static const activity_id ACT_TREE_COMMUNION( "ACT_TREE_COMMUNION" );
 static const activity_id ACT_TRY_SLEEP( "ACT_TRY_SLEEP" );
 static const activity_id ACT_VIBE( "ACT_VIBE" );
 static const activity_id ACT_WAIT( "ACT_WAIT" );
 static const activity_id ACT_WAIT_FOLLOWERS( "ACT_WAIT_FOLLOWERS" );
 static const activity_id ACT_WAIT_NPC( "ACT_WAIT_NPC" );
 static const activity_id ACT_WAIT_STAMINA( "ACT_WAIT_STAMINA" );
 
 static const addiction_id addiction_opiate( "opiate" );
@@ -2519,60 +2520,62 @@ void Character::process_turn()
         int temp_norm_scent = INT_MIN;
         bool found_intensity = false;
         for( const trait_id &mut : get_functioning_mutations() ) {
             const std::optional<int> &scent_intensity = mut->scent_intensity;
             if( scent_intensity ) {
                 found_intensity = true;
                 temp_norm_scent = std::max( temp_norm_scent, *scent_intensity );
             }
         }
         if( found_intensity ) {
             norm_scent = temp_norm_scent;
         }
 
         norm_scent = enchantment_cache->modify_value( enchant_vals::mod::SCENT_MASK, norm_scent );
         //mask from scent altering items;
         norm_scent += mask_intensity;
 
         // Scent increases fast at first, and slows down as it approaches normal levels.
         // Estimate it will take about norm_scent * 2 turns to go from 0 - norm_scent / 2
         // Without smelly trait this is about 1.5 hrs. Slows down significantly after that.
         if( scent < rng( 0, norm_scent ) ) {
             scent++;
         }
 
         // Unusually high scent decreases steadily until it reaches normal levels.
         if( scent > norm_scent ) {
             scent--;
         }
     }
 
+    update_wounds( 1_turns );
+
     // We can dodge again! Assuming we can actually move...
     if( in_sleep_state() ) {
         blocks_left = 0;
         set_dodges_left( 0 );
     } else if( moves > 0 ) {
         blocks_left = get_num_blocks();
         set_dodges_left( get_num_dodges() );
     }
 
     // auto-learning. This is here because skill-increases happens all over the place:
     // SkillLevel::readBook (has no connection to the skill or the player),
     // player::read, player::practice, ...
     // Check for spontaneous discovery of martial art styles
     for( auto &style : autolearn_martialart_types() ) {
         const matype_id &ma( style );
 
         if( !martial_arts_data->has_martialart( ma ) && can_autolearn( ma ) ) {
             martial_arts_data->add_martialart( ma );
             add_msg_if_player( m_info, _( "You have learned a new style: %s!" ), ma.obj().name );
         }
     }
 
     // Update time spent conscious in this overmap tile for the Nomad traits.
     if( !is_npc() && ( has_trait( trait_NOMAD ) || has_trait( trait_NOMAD2 ) ||
                        has_trait( trait_NOMAD3 ) ) &&
         !has_effect( effect_sleep ) && !has_effect( effect_narcosis ) ) {
         const tripoint_abs_omt ompos = pos_abs_omt();
         const point_abs_omt pos = ompos.xy();
         if( overmap_time.find( pos ) == overmap_time.end() ) {
             overmap_time[pos] = 1_turns;
@@ -7930,60 +7933,75 @@ void Character::update_cached_mutations()
                 }
             }
             cached_mutations.erase( mut );
             mutation_loss_effect( mut );
             do_mutation_updates();
         }
     }
     for( const trait_id &mut : mutations_to_add ) {
         for( auto &iter : cached_mutations ) {
             if( are_opposite_traits( iter.first, mut ) || b_is_higher_trait_of_a( iter.first, mut )
                 || are_same_type_traits( iter.first, mut ) ) {
                 ++iter.second.corrupted;
                 if( my_mutations.count( iter.first ) ) {
                     ++my_mutations[iter.first].corrupted;
                 }
                 if( iter.second.corrupted == 1 ) {
                     mutation_loss_effect( iter.first );
                     do_mutation_updates();
                 }
             }
         }
         cached_mutations.emplace( mut, trait_data() );
         mutation_effect( mut, true );
         do_mutation_updates();
     }
     mutations_to_add.clear();
     mutations_to_remove.clear();
     trait_flag_cache.clear();
 }
 
+void Character::apply_wound( bodypart_id bp, wound_type_id wd )
+{
+    bodypart &body_bp = body.at( bp.id() );
+    body_bp.add_wound( wd );
+    morale->on_stat_change( "perceived_pain", get_perceived_pain() );
+}
+
+void Character::update_wounds( time_duration time_passed )
+{
+    for( auto &bp : body ) {
+        bp.second.update_wounds( time_passed );
+    }
+    morale->on_stat_change( "perceived_pain", get_perceived_pain() );
+}
+
 void Character::passive_absorb_hit( const bodypart_id &bp, damage_unit &du ) const
 {
     // >0 check because some mutations provide negative armor
     // Thin skin check goes before subdermal armor plates because SUBdermal
     if( du.amount > 0.0f ) {
         du.amount -= mutation_armor( bp, du );
         du.amount -= bp->damage_resistance( du );
     }
     du.amount -= bionic_armor_bonus( bp, du.type ); //Check for passive armor bionics
     du.amount -= mabuff_armor_bonus( du.type );
     du.amount = std::max( 0.0f, du.amount );
 }
 
 void Character::did_hit( Creature &target )
 {
     enchantment_cache->cast_hit_you( *this, target );
 }
 
 ret_val<void> Character::can_wield( const item &it ) const
 {
     if( it.has_flag( flag_INTEGRATED ) ) {
         return ret_val<void>::make_failure( _( "You can't wield a part of your body." ) );
     }
     if( has_effect( effect_incorporeal ) ) {
         return ret_val<void>::make_failure( _( "You can't wield anything while incorporeal." ) );
     }
     if( !has_min_manipulators() ) {
         return ret_val<void>::make_failure(
                    _( "You need at least one arm available to even consider wielding something." ) );
     }
@@ -8350,60 +8368,84 @@ void Character::apply_damage( Creature *source, bodypart_id hurt, int dam,
     if( !weapon.is_null() && !can_wield( weapon ).success() &&
         can_drop( weapon ).success() ) {
         add_msg_if_player( _( "You are no longer able to wield your %s and drop it!" ),
                            weapon.display_name() );
         put_into_vehicle_or_drop( *this, item_drop_reason::tumbling, { weapon } );
         i_rem( &weapon );
     }
     if( has_effect( effect_mending, part_to_damage.id() ) && ( source == nullptr ||
             !source->is_hallucination() ) ) {
         effect &e = get_effect( effect_mending, part_to_damage );
         float remove_mend = dam / 20.0f;
         e.mod_duration( -e.get_max_duration() * remove_mend );
     }
 
     if( dam > get_painkiller() ) {
         on_hurt( source );
     }
 
     if( !bypass_med ) {
         // remove healing effects if damaged
         int remove_med = roll_remainder( dam / 5.0f );
         if( remove_med > 0 && has_effect( effect_bandaged, part_to_damage.id() ) ) {
             remove_med -= reduce_healing_effect( effect_bandaged, remove_med, part_to_damage );
         }
         if( remove_med > 0 && has_effect( effect_disinfected, part_to_damage.id() ) ) {
             reduce_healing_effect( effect_disinfected, remove_med, part_to_damage );
         }
     }
 }
 
+void Character::apply_random_wound( bodypart_id bp, const damage_instance &d )
+{
+    if( x_in_y( 1.0f - get_option<float>( "WOUND_CHANCE" ), 1.0f ) ) {
+        return;
+    }
+
+    weighted_int_list<wound_type_id> possible_wounds;
+    for( const weighted_object<int, bp_wounds> &wd : bp->potential_wounds ) {
+        for( const damage_unit &du : d.damage_units ) {
+            const bool damage_within_limits =
+                du.amount >= wd.obj.damage_required.first &&
+                du.amount <= wd.obj.damage_required.second;
+            const bool damage_type_matches = std::find( wd.obj.damage_type.begin(), wd.obj.damage_type.end(),
+                                             du.type ) != wd.obj.damage_type.end();
+            if( damage_within_limits && damage_type_matches ) {
+                possible_wounds.add( wd.obj.id, wd.weight );
+            }
+        }
+    }
+    if( !possible_wounds.empty() ) {
+        apply_wound( bp, *possible_wounds.pick() );
+    }
+}
+
 dealt_damage_instance Character::deal_damage( Creature *source, bodypart_id bp,
         const damage_instance &d, const weakpoint_attack &attack, const weakpoint & )
 {
     const map &here = get_map();
 
     if( has_effect( effect_incorporeal ) || has_flag( json_flag_CANNOT_TAKE_DAMAGE ) ) {
         return dealt_damage_instance();
     }
 
     //damage applied here
     dealt_damage_instance dealt_dams = Creature::deal_damage( source, bp, d, attack );
     //block reduction should be by applied this point
     int dam = dealt_dams.total_damage();
 
     const tripoint_bub_ms pos = pos_bub( here );
 
     // TODO: Pre or post blit hit tile onto "this"'s location here
     if( dam > 0 && get_player_view().sees( here, pos ) ) {
         g->draw_hit_player( *this, dam );
 
         if( is_avatar() && source ) {
             const tripoint_bub_ms source_pos = source->pos_bub( here );
 
             //monster hits player melee
             SCT.add( pos.xy().raw(),
                      direction_from( point::zero, point( pos.x() - source_pos.x(), pos.y() - source_pos.y() ) ),
                      get_hp_bar( dam, get_hp_max( bp ) ).first, m_bad, body_part_name( bp ), m_neutral );
         }
     }
 
@@ -8466,60 +8508,62 @@ dealt_damage_instance Character::deal_damage( Creature *source, bodypart_id bp,
         if( !du.type->melee_only ) {
             dealt_ranged = true;
         } else {
             dealt_melee = true;
         }
     }
     sum_cover += worn.sum_filthy_cover( dealt_ranged, dealt_melee, bp );
 
     // Chance of infection is damage (with cut and stab x4) * sum of coverage on affected body part, in percent.
     // i.e. if the body part has a sum of 100 coverage from filthy clothing,
     // each point of damage has a 1% change of causing infection.
     // if the bodypart doesn't bleed, it doesn't have blood, and cannot get infected
     if( sum_cover > 0 && !bp->has_flag( json_flag_BIONIC_LIMB ) ) {
         // FIXME: Hardcoded damage types
         const int cut_type_dam = dealt_dams.type_damage( damage_cut ) +
                                  dealt_dams.type_damage( damage_stab );
         const int combined_dam = dealt_dams.type_damage( damage_bash ) + ( cut_type_dam * 4 );
         const int infection_chance = ( combined_dam * sum_cover ) / 100;
         if( x_in_y( infection_chance, 100 ) ) {
             if( has_effect( effect_bite, bp.id() ) ) {
                 add_effect( effect_bite, 40_minutes, bp, true );
             } else if( has_effect( effect_infected, bp.id() ) ) {
                 add_effect( effect_infected, 25_minutes, bp, true );
             } else {
                 add_effect( effect_bite, 1_turns, bp, true );
             }
             add_msg_if_player( _( "Filth from your clothing has been embedded deep in the wound." ) );
         }
     }
 
+    apply_random_wound( bp, d );
+
     on_hurt( source );
     return dealt_dams;
 }
 
 int Character::reduce_healing_effect( const efftype_id &eff_id, int remove_med,
                                       const bodypart_id &hurt )
 {
     effect &e = get_effect( eff_id, hurt );
     int intensity = e.get_intensity();
     if( remove_med < intensity ) {
         if( eff_id == effect_bandaged ) {
             add_msg_if_player( m_bad, _( "Bandages on your %s were damaged!" ), body_part_name( hurt ) );
         } else  if( eff_id == effect_disinfected ) {
             add_msg_if_player( m_bad, _( "You got some filth on your disinfected %s!" ),
                                body_part_name( hurt ) );
         }
     } else {
         if( eff_id == effect_bandaged ) {
             add_msg_if_player( m_bad, _( "Bandages on your %s were destroyed!" ),
                                body_part_name( hurt ) );
         } else  if( eff_id == effect_disinfected ) {
             add_msg_if_player( m_bad, _( "Your %s is no longer disinfected!" ), body_part_name( hurt ) );
         }
     }
     e.mod_duration( -6_hours * remove_med );
     return intensity;
 }
 
 void Character::heal_bp( bodypart_id bp, int dam )
 {
@@ -12771,60 +12815,72 @@ int Character::get_lift_str() const
         str *= 1.35;
     } else if( has_trait( trait_BADBACK ) ) {
         str /= 1.35;
     }
     return str;
 }
 
 int Character::get_lift_assist() const
 {
     int result = 0;
     for( const Character *guy : get_crafting_helpers() ) {
         result += guy->get_lift_str();
     }
     return result;
 }
 
 bool Character::immune_to( const bodypart_id &bp, damage_unit dam ) const
 {
     if( is_immune_damage( dam.type ) ||
         has_effect( effect_incorporeal ) || has_flag( json_flag_CANNOT_TAKE_DAMAGE ) ) {
         return true;
     }
 
     passive_absorb_hit( bp, dam );
 
     worn.damage_mitigate( bp, dam );
 
     return dam.amount <= 0;
 }
 
+int Character::get_pain() const
+{
+    int p = 0;
+    for( const std::pair<const bodypart_str_id, bodypart> &bp : get_body() ) {
+        for( const wound &wd : bp.second.get_wounds() ) {
+            p += wd.get_pain();
+        }
+    }
+
+    return p + Creature::get_pain();
+}
+
 int Character::mod_pain( int npain )
 {
     if( npain > 0 ) {
         double mult = enchantment_cache->get_value_multiply( enchant_vals::mod::PAIN );
         if( has_flag( json_flag_PAIN_IMMUNE ) || has_effect( effect_narcosis ) ) {
             return 0;
         }
         // if there is a positive multiplier we always want to add at least 1 pain
         if( mult > 0 ) {
             npain += std::max( 1, roll_remainder( npain * mult ) );
         }
         if( mult < 0 ) {
             npain = roll_remainder( npain * ( 1 + mult ) );
         }
         npain += enchantment_cache->get_value_add( enchant_vals::mod::PAIN );
 
         // no matter how powerful the enchantment if we are gaining pain we don't lose any
         npain = std::max( 0, npain );
     }
     Creature::mod_pain( npain );
     return npain;
 }
 
 void Character::set_pain( int npain )
 {
     const int prev_pain = get_perceived_pain();
     Creature::set_pain( npain );
     const int cur_pain = get_perceived_pain();
 
     if( cur_pain != prev_pain ) {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return get_steed_type() != steed_type::NONE || mode->type() != move_mode_type::RUNNING || can_run();
}

void Character::expose_to_disease( const diseasetype_id &dis_type )
{
    const std::optional<int> &healt_thresh = dis_type->health_threshold;
    if( healt_thresh && healt_thresh.value() < get_lifestyle() ) {
        return;
    }

        return dealt_damage_instance();
    }

    //damage applied here
    dealt_damage_instance dealt_dams = Creature::deal_damage( source, bp, d, attack );
    //block reduction should be by applied this point
    int dam = dealt_dams.total_damage();

    const tripoint_bub_ms pos = pos_bub( here );

    // TODO: Pre or post blit hit tile onto "this"'s location here
    if( dam > 0 && get_player_view().sees( here, pos ) ) {
        g->draw_hit_player( *this, dam );

        if( is_avatar() && source ) {
            const tripoint_bub_ms source_pos = source->pos_bub( here );

            //monster hits player melee
            SCT.add( pos.xy().raw(),
                     direction_from( point::zero, point( pos.x() - source_pos.x(), pos.y() - source_pos.y() ) ),
                     get_hp_bar( dam, get_hp_max( bp ) ).first, m_bad, body_part_name( bp ), m_neutral );
        }

```

### The later fix (da2ca5ba05ed96fe3046f71750a9cd4867983251, 0 days later): fix weighted_int_list iteration (#82859)
```
da2ca5ba05ed96fe3046f71750a9cd4867983251
2025-09-12
fix weighted_int_list iteration (#82859)

Co-authored-by: mqrause <martin@qrause.de>

diff --git a/src/character.cpp b/src/character.cpp
index 7db6bee8c1..28e73fb7a6 100644
--- a/src/character.cpp
+++ b/src/character.cpp
@@ -8400,19 +8400,18 @@ void Character::apply_random_wound( bodypart_id bp, const damage_instance &d )
     if( x_in_y( 1.0f - get_option<float>( "WOUND_CHANCE" ), 1.0f ) ) {
         return;
     }
 
     weighted_int_list<wound_type_id> possible_wounds;
-    for( const weighted_object<int, bp_wounds> &wd : bp->potential_wounds ) {
+    for( const std::pair<bp_wounds, int> &wd : bp->potential_wounds ) {
         for( const damage_unit &du : d.damage_units ) {
-            const bool damage_within_limits =
-                du.amount >= wd.obj.damage_required.first &&
-                du.amount <= wd.obj.damage_required.second;
-            const bool damage_type_matches = std::find( wd.obj.damage_type.begin(), wd.obj.damage_type.end(),
-                                             du.type ) != wd.obj.damage_type.end();
+            const bool damage_within_limits = du.amount >= wd.first.damage_required.first &&
+                                              du.amount <= wd.first.damage_required.second;
+            const bool damage_type_matches = std::find( wd.first.damage_type.begin(),
+                                             wd.first.damage_type.end(), du.type ) != wd.first.damage_type.end();
             if( damage_within_limits && damage_type_matches ) {
-                possible_wounds.add( wd.obj.id, wd.weight );
+                possible_wounds.add( wd.first.id, wd.second );
             }
         }
     }
     if( !possible_wounds.empty() ) {
         apply_wound( bp, *possible_wounds.pick() );

```


## base: 62bd662:mod_manager.cpp

commit 62bd6629661fc3a6faca62cd59cc7a92ef9a1d94 (2025-04-06): Add a modinfo conflicts field and prevent Iso Protocol and GG from testing together (#80465)
file: src/mod_manager.cpp

### The change
```
diff --git a/src/mod_manager.cpp b/src/mod_manager.cpp
index c05ac1963b..adc763c20b 100644
--- a/src/mod_manager.cpp
+++ b/src/mod_manager.cpp
@@ -257,81 +257,83 @@ void mod_manager::load_modfile( const JsonObject &jo, const cata_path &path )
                 p_cat = { static_cast<int>( i ), get_mod_list_categories()[i].second };
                 bCatFound = true;
                 break;
             }
         }
 
         if( !bCatFound && !m_cat.empty() ) {
             m_cat.clear();
         } else {
             break;
         }
     } while( !bCatFound );
 
     MOD_INFORMATION modfile;
     modfile.ident = m_ident;
     modfile.name_ = m_name;
     modfile.category = p_cat;
 
     std::string mod_json_path;
     if( assign( jo, "path", mod_json_path ) ) {
         modfile.path = path / mod_json_path;
     } else {
         modfile.path = path;
     }
 
     assign( jo, "authors", modfile.authors );
     assign( jo, "maintainers", modfile.maintainers );
     assign( jo, "description", modfile.description );
     assign( jo, "version", modfile.version );
     assign( jo, "dependencies", modfile.dependencies );
+    assign( jo, "conflicts", modfile.conflicts );
     assign( jo, "core", modfile.core );
     assign( jo, "obsolete", modfile.obsolete );
     assign( jo, "loading_images", modfile.loading_images );
 
     if( std::find( modfile.dependencies.begin(), modfile.dependencies.end(),
                    modfile.ident ) != modfile.dependencies.end() ) {
         jo.throw_error_at( "dependencies", "mod specifies self as a dependency" );
     }
 
     mod_map[modfile.ident] = std::move( modfile );
 }
 
 bool mod_manager::set_default_mods( const t_mod_list &mods )
 {
     default_mods = mods;
     return write_to_file( PATH_INFO::mods_user_default(), [&]( std::ostream & fout ) {
         JsonOut json( fout, true ); // pretty-print
         json.start_object();
         json.member( "type", "MOD_INFO" );
         json.member( "id", "user:default" );
         json.member( "dependencies" );
+        json.member( "conflicts" );
         json.write( mods );
         json.end_object();
     }, _( "list of default mods" ) );
 }
 
 bool mod_manager::copy_mod_contents( const t_mod_list &mods_to_copy,
                                      const cata_path &output_base_path )
 {
     if( mods_to_copy.empty() ) {
         // nothing to copy, so technically we succeeded already!
         return true;
     }
     std::vector<std::string> search_extensions;
     search_extensions.emplace_back( ".json" );
 
     DebugLog( D_INFO, DC_ALL ) << "Copying mod contents into directory: " << output_base_path;
 
     if( !assure_dir_exist( output_base_path ) ) {
         DebugLog( D_ERROR, DC_ALL ) << "Unable to create or open mod directory at [" << output_base_path <<
                                     "] for saving";
         return false;
     }
 
     for( size_t i = 0; i < mods_to_copy.size(); ++i ) {
         const MOD_INFORMATION &mod = *mods_to_copy[i];
 
         // now to get all of the json files inside of the mod and get them ready to copy
         auto input_files = get_files_from_path( ".json", mod.path, true, true );
         auto input_dirs  = get_directories_with( search_extensions, mod.path, true );
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        JsonOut json( fout, true ); // pretty-print
        json.start_object();
        json.member( "type", "MOD_INFO" );
        json.member( "id", "user:default" );
        json.member( "dependencies" );
        json.member( "conflicts" );
        json.write( mods );
        json.end_object();
    }, _( "list of default mods" ) );
}

bool mod_manager::copy_mod_contents( const t_mod_list &mods_to_copy,
                                     const cata_path &output_base_path )
{
    if( mods_to_copy.empty() ) {
        // nothing to copy, so technically we succeeded already!
        return true;
    }
    std::vector<std::string> search_extensions;
    search_extensions.emplace_back( ".json" );

    DebugLog( D_INFO, DC_ALL ) << "Copying mod contents into directory: " << output_base_path;

    if( !assure_dir_exist( output_base_path ) ) {
        DebugLog( D_ERROR, DC_ALL ) << "Unable to create or open mod directory at [" << output_base_path <<
                                    "] for saving";
        return false;
    }

    for( size_t i = 0; i < mods_to_copy.size(); ++i ) {
        const MOD_INFORMATION &mod = *mods_to_copy[i];

        // now to get all of the json files inside of the mod and get them ready to copy
        auto input_files = get_files_from_path( ".json", mod.path, true, true );
        auto input_dirs  = get_directories_with( search_extensions, mod.path, true );

        cata_path mod_base_path = mod.path;

        if( input_files.empty() && mod.path.get_relative_path().filename().u8string() == MOD_SEARCH_FILE ) {
            // Self contained mod, all data is inside the modinfo.json file
            input_files.push_back( mod.path );
            mod_base_path = mod.path.parent_path();
        }

```

### The later fix (ab09eaa42e51a408c63c70a5883856c081d65afa, 7 days later): Fix saving default mod list (#80552)
```
ab09eaa42e51a408c63c70a5883856c081d65afa
2025-04-13
Fix saving default mod list (#80552)

* Fix saving default mod list

* Oops wrong line

diff --git a/src/mod_manager.cpp b/src/mod_manager.cpp
index adc763c20b..32ea710521 100644
--- a/src/mod_manager.cpp
+++ b/src/mod_manager.cpp
@@ -303,12 +303,12 @@ bool mod_manager::set_default_mods( const t_mod_list &mods )
     return write_to_file( PATH_INFO::mods_user_default(), [&]( std::ostream & fout ) {
         JsonOut json( fout, true ); // pretty-print
         json.start_object();
         json.member( "type", "MOD_INFO" );
         json.member( "id", "user:default" );
+        json.member( "conflicts", std::vector<std::string>() );
         json.member( "dependencies" );
-        json.member( "conflicts" );
         json.write( mods );
         json.end_object();
     }, _( "list of default mods" ) );
 }
 

```


## base: ccedab9:player_activity.cpp

commit ccedab93dced50cc70986809fd053890519d3eea (2015-02-08): Workaround issue where activity is invalidated during complete_craft(). Fixes #10970
file: src/player_activity.cpp

### The change
```
diff --git a/src/player_activity.cpp b/src/player_activity.cpp
index 0d5f3e00f2..8ce3eee887 100644
--- a/src/player_activity.cpp
+++ b/src/player_activity.cpp
@@ -205,65 +205,67 @@ void player_activity::do_turn( player *p )
     }
 
     if (is_complete()) {
         finish( p );
     }
 }
 
 
 void player_activity::finish( player *p )
 {
     switch (type) {
         case ACT_RELOAD:
             activity_handlers::reload_finish( this, p );
             break;
         case ACT_READ:
             p->do_read(&(p->i_at(position)));
             if (type == ACT_NULL) {
                 add_msg(_("You finish reading."));
             }
             break;
         case ACT_WAIT:
         case ACT_WAIT_WEATHER:
             add_msg(_("You finish waiting."));
             type = ACT_NULL;
             break;
         case ACT_CRAFT:
             p->complete_craft();
             type = ACT_NULL;
             break;
         case ACT_LONGCRAFT:
-            p->complete_craft();
-            type = ACT_NULL;
             {
                 int batch_size = values.front();
-                if( p->making_would_work( p->lastrecipe, batch_size ) ) {
+                p->complete_craft();
+                // Workaround for a bug where longcraft can be unset in complete_craft().
+                if( type == ACT_LONGCRAFT &&
+                    p->making_would_work( p->lastrecipe, batch_size ) ) {
+                    type = ACT_NULL;
                     p->make_all_craft(p->lastrecipe, batch_size);
                 }
             }
             break;
         case ACT_FORAGE:
             activity_handlers::forage_finish( this, p );
             type = ACT_NULL;
             break;
         case ACT_DISASSEMBLE:
             p->complete_disassemble();
             type = ACT_NULL;
             break;
         case ACT_BUTCHER:
             activity_handlers::butcher_finish( this, p );
             type = ACT_NULL;
             break;
         case ACT_LONGSALVAGE:
             activity_handlers::longsalvage_finish( this, p );
             break;
         case ACT_VEHICLE:
             activity_handlers::vehicle_finish( this, p );
             break;
         case ACT_BUILD:
             complete_construction();
             type = ACT_NULL;
             break;
         case ACT_TRAIN:
             activity_handlers::train_finish( this, p );
             break;
         case ACT_FIRSTAID:

```

### The later fix (00473f696cbf4db6ed18a6759c5a2c4e17442d97, 6 days later): Fix eternal crafting.
```
00473f696cbf4db6ed18a6759c5a2c4e17442d97
2015-02-14
Fix eternal crafting.



diff --git a/src/player_activity.cpp b/src/player_activity.cpp
index 775ed5398f..de78cc2abc 100644
--- a/src/player_activity.cpp
+++ b/src/player_activity.cpp
@@ -245,15 +245,14 @@ void player_activity::finish( player *p )
             break;
         case ACT_LONGCRAFT:
             {
                 int batch_size = values.front();
                 p->complete_craft();
+		type = ACT_NULL;
                 // Workaround for a bug where longcraft can be unset in complete_craft().
-                if( type == ACT_LONGCRAFT &&
-                    p->making_would_work( p->lastrecipe, batch_size ) ) {
-                    type = ACT_NULL;
-                    p->make_all_craft(p->lastrecipe, batch_size);
+                if( p->making_would_work( p->lastrecipe, batch_size ) ) {
+                    p->make_all_craft( p->lastrecipe, batch_size );
                 }
             }
             break;
         case ACT_FORAGE:
             activity_handlers::forage_finish( this, p );

```


## base: 6a75336:map.cpp

commit 6a7533634729870c5bfa063511ec2deb420d9a28 (2013-04-04): The payoff, qualify map::ter() as fully const.
file: map.cpp

### The change
```
diff --git a/map.cpp b/map.cpp
index 0f8e0107bf..1fed96f564 100644
--- a/map.cpp
+++ b/map.cpp
@@ -743,65 +743,64 @@ bool map::displace_water (const int x, const int y)
         { // we do 2 passes.
         // first, count how many non-water places around
         // then choose one within count and fill it with water on second pass
             if (pass)
             {
                 sel_place = rng (0, dis_places - 1);
                 dis_places = 0;
             }
             for (int tx = -1; tx <= 1; tx++)
                 for (int ty = -1; ty <= 1; ty++)
                 {
                     if ((!tx && !ty) || move_cost_ter_only(x + tx, y + ty) == 0)
                         continue;
                     ter_id ter0 = ter (x + tx, y + ty);
                     if (ter0 == t_water_sh ||
                         ter0 == t_water_dp)
                         continue;
                     if (pass && dis_places == sel_place)
                     {
                         ter (x + tx, y + ty) = t_water_sh;
                         ter (x, y) = t_dirt;
                         return true;
                     }
                     dis_places++;
                 }
         }
     }
     return false;
 }
 
-ter_id& map::ter(const int x, const int y)
+const ter_id& map::ter(const int x, const int y) const
 {
  if (!INBOUNDS(x, y)) {
-  nulter = t_null;
-  return nulter;	// Out-of-bounds - null terrain
+  return t_null;
  }
 /*
  int nonant;
  cast_to_nonant(x, y, nonant);
 */
  const int nonant = int(x / SEEX) + int(y / SEEY) * my_MAPSIZE;
 
  const int lx = x % SEEX;
  const int ly = y % SEEY;
  return grid[nonant]->ter[lx][ly];
 }
 
 void map::ter_set(const int x, const int y, const ter_id new_terrain)
 {
  if (!INBOUNDS(x, y)) {
   return;
  }
 
  const int nonant = int(x / SEEX) + int(y / SEEY) * my_MAPSIZE;
 
  const int lx = x % SEEX;
  const int ly = y % SEEY;
  grid[nonant]->ter[lx][ly] = new_terrain;
 }
 
 bool map::is_indoor(const int x, const int y)
 {
  if (!INBOUNDS(x, y))
   return false;
 

```

### The later fix (cae16d32b114101f8848cbd29f0ff99261089f43, 1 days later): Return a copy of a ter_id instead of a reference to avoid crashing.
```
cae16d32b114101f8848cbd29f0ff99261089f43
2013-04-05
Return a copy of a ter_id instead of a reference to avoid crashing.



diff --git a/map.cpp b/map.cpp
index cad446a3e5..a0b72d8ca2 100644
--- a/map.cpp
+++ b/map.cpp
@@ -768,11 +768,11 @@ bool map::displace_water (const int x, const int y)
         }
     }
     return false;
 }
 
-const ter_id& map::ter(const int x, const int y) const
+ter_id map::ter(const int x, const int y) const
 {
  if (!INBOUNDS(x, y)) {
   return t_null;
  }
 /*

```


## base: 9609bad:item.cpp

commit 9609bad7dbecdf592c5c56c2dd2bb05429ee84cd (2023-03-02): Interface option to place asterisk before or after item's name (#62462)
file: src/item.cpp

### The change
```
diff --git a/src/item.cpp b/src/item.cpp
index 575bcc640f..2feae1f4b5 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -6310,66 +6310,72 @@ std::string item::degradation_symbol() const
     const int inc = max_damage() / 5;
     const int dgr_lvl = degradation() / ( inc > 0 ? inc : 1 );
     std::string dgr_symbol;
 
     switch( dgr_lvl ) {
         case 0:
             dgr_symbol = colorize( "\u2588", c_light_green );
             break;
         case 1:
             dgr_symbol = colorize( "\u2587", c_yellow );
             break;
         case 2:
             dgr_symbol = colorize( "\u2585", c_magenta );
             break;
         case 3:
             dgr_symbol = colorize( "\u2583", c_light_red );
             break;
         default:
             dgr_symbol = colorize( "\u2581", c_red );
             break;
     }
     return degrade_increments() == 0 ? "" : dgr_symbol;
 }
 
 std::string item::tname( unsigned int quantity, bool with_prefix, unsigned int truncate,
                          bool with_contents_full, bool with_collapsed, bool with_contents_abbrev ) const
 {
     // item damage and/or fouling level
     std::string damtext;
 
+    if( get_option<std::string>( "ASTERISK_POSITION" ) == "prefix" ) {
+        if( is_favorite ) {
+            damtext = _( "* " ); // Display asterisk for favorite items, before item's name
+        }
+    }
+
     // for portions of string that have <color_ etc in them, this aims to truncate the whole string correctly
     unsigned int truncate_override = 0;
 
     if( ( damage() != 0 || ( degradation() > 0 && degradation() >= max_damage() / 5 ) ||
           ( get_option<bool>( "ITEM_HEALTH_BAR" ) && is_armor() ) ) && !is_null() && with_prefix ) {
-        damtext = durability_indicator();
+        damtext += durability_indicator();
         if( get_option<bool>( "ITEM_HEALTH_BAR" ) ) {
             // get the utf8 width of the tags
             truncate_override = utf8_width( damtext, false ) - utf8_width( damtext, true );
         }
     }
     if( !faults.empty() ) {
         bool silent = true;
         for( const auto &fault : faults ) {
             if( !fault->has_flag( flag_SILENT ) ) {
                 silent = false;
                 break;
             }
         }
         if( silent ) {
             damtext.insert( 0, dirt_symbol() );
         } else {
             damtext.insert( 0, _( "faulty " ) + dirt_symbol() );
         }
     }
 
     std::string vehtext;
     if( is_engine() && engine_displacement() > 0 ) {
         vehtext = string_format( pgettext( "vehicle adjective", "%2.1fL " ),
                                  engine_displacement() / 100.0f );
 
     } else if( is_wheel() && type->wheel->diameter > 0 ) {
         vehtext = string_format( pgettext( "vehicle adjective", "%d\" " ), type->wheel->diameter );
     }
 
     std::string burntext;
@@ -6565,62 +6571,64 @@ std::string item::tname( unsigned int quantity, bool with_prefix, unsigned int t
             tagtext += pgettext( "The radio mod is associated with the [G]reen button.", "G)" );
         } else {
             debugmsg( "Why is the radio neither red, blue, nor green?" );
             tagtext += "?)";
         }
     }
 
     if( has_flag( flag_WET ) || wetness ) {
         tagtext += _( " (wet)" );
     }
     if( already_used_by_player( player_character ) ) {
         tagtext += _( " (used)" );
     }
     if( active && ( has_flag( flag_WATER_EXTINGUISH ) || has_flag( flag_LITCIG ) ) ) {
         tagtext += _( " (lit)" );
     } else if( has_flag( flag_IS_UPS ) && get_var( "cable" ) == "plugged_in" ) {
         tagtext += _( " (plugged in)" );
     } else if( active && !has_temperature() && !is_corpse() &&
                !string_ends_with( typeId().str(), "_on" ) ) {
         // Usually the items whose ids end in "_on" have the "active" or "on" string already contained
         // in their name, also food is active while it rots.
         tagtext += _( " (active)" );
     }
 
     if( all_pockets_sealed() ) {
         tagtext += _( " (sealed)" );
     } else if( any_pockets_sealed() ) {
         tagtext += _( " (part sealed)" );
     }
 
-    if( is_favorite ) {
-        tagtext += _( " *" ); // Display asterisk for favorite items
+    if( get_option<std::string>( "ASTERISK_POSITION" ) == "suffix" ) {
+        if( is_favorite ) {
+            tagtext += _( " *" ); // Display asterisk for favorite items, after item's name
+        }
     }
 
     std::string modtext;
     if( gunmod_find( itype_barrel_small ) ) {
         modtext += _( "sawn-off " );
     }
     if( is_gun() && has_flag( flag_REMOVED_STOCK ) ) {
         modtext += _( "pistol " );
     }
     if( is_relic() && relic_data->max_charges() > 0 && relic_data->charges_per_use() > 0 ) {
         tagtext += string_format( " (%d/%d)", relic_data->charges(), relic_data->max_charges() );
     }
     if( has_flag( flag_DIAMOND ) ) {
         modtext += std::string( pgettext( "Adjective, as in diamond katana", "diamond" ) ) + " ";
     }
 
     //~ This is a string to construct the item name as it is displayed. This format string has been added for maximum flexibility. The strings are: %1$s: Damage text (e.g. "bruised"). %2$s: burn adjectives (e.g. "burnt"). %3$s: tool modifier text (e.g. "atomic"). %4$s: vehicle part text (e.g. "3.8-Liter"). $5$s: main item text (e.g. "apple"). %6s: tags (e.g. "(wet) (poor fit)").%7s: inner contents suffix (e.g. " > rock" or " > 5 items").
     std::string ret = string_format( _( "%1$s%2$s%3$s%4$s%5$s%6$s%7$s" ), damtext, burntext, modtext,
                                      vehtext, maintext, tagtext, contents_suffix_text );
 
     if( truncate != 0 ) {
         ret = utf8_truncate( ret, truncate + truncate_override );
     }
 
     if( item_vars.find( "item_note" ) != item_vars.end() ) {
         //~ %s is an item name. This style is used to denote items with notes.
         return string_format( _( "*%s*" ), ret );
     } else {
         return ret;
     }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return degrade_increments() == 0 ? "" : dgr_symbol;
}

std::string item::tname( unsigned int quantity, bool with_prefix, unsigned int truncate,
                         bool with_contents_full, bool with_collapsed, bool with_contents_abbrev ) const
{
    // item damage and/or fouling level
    std::string damtext;

    if( get_option<std::string>( "ASTERISK_POSITION" ) == "prefix" ) {
        if( is_favorite ) {
            damtext = _( "* " ); // Display asterisk for favorite items, before item's name
        }
    }

```

### The later fix (7c2b7d061eb380f4c7ae78e1d6c4ef76e7d8ff13, 9 days later): Auto pickup+favorites bug fix#64038 (#64130)
```
7c2b7d061eb380f4c7ae78e1d6c4ef76e7d8ff13
2023-03-11
Auto pickup+favorites bug fix#64038 (#64130)

* Adding AutoPickup rules that are favorited appends a " *" character - adjusted tnam() logic to use with_prefix flag in the check to allow dev control over thsi behavior.

* Update src/item.cpp

Added suggestion

Co-authored-by: github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com>

---------

Co-authored-by: github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com>

diff --git a/src/item.cpp b/src/item.cpp
index 49a0943d73..43b060267e 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -6349,11 +6349,11 @@ std::string item::tname( unsigned int quantity, bool with_prefix, unsigned int t
                          bool with_contents_full, bool with_collapsed, bool with_contents_abbrev ) const
 {
     // item damage and/or fouling level
     std::string damtext;
 
-    if( get_option<std::string>( "ASTERISK_POSITION" ) == "prefix" ) {
+    if( get_option<std::string>( "ASTERISK_POSITION" ) == "prefix" && with_prefix ) {
         if( is_favorite ) {
             damtext = _( "* " ); // Display asterisk for favorite items, before item's name
         }
     }
 

```


## base: bcb35cb:sdltiles.cpp

commit bcb35cb0dd21741cae08720137044ad68bc6772b (2018-04-13): Use random_entry functions instead of manually doing it
file: src/sdltiles.cpp

### The change
```
diff --git a/src/sdltiles.cpp b/src/sdltiles.cpp
index f989cd4412..c147e7a6be 100644
--- a/src/sdltiles.cpp
+++ b/src/sdltiles.cpp
@@ -2091,65 +2091,61 @@ void sfx::load_sound_effects( JsonObject &jsobj ) {
 
 void sfx::load_playlist( JsonObject &jsobj )
 {
     JsonArray jarr = jsobj.get_array( "playlists" );
     while( jarr.has_more() ) {
         JsonObject playlist = jarr.next_object();
 
         const std::string playlist_id = playlist.get_string( "id" );
         music_playlist playlist_to_load;
         playlist_to_load.shuffle = playlist.get_bool( "shuffle", false );
 
         JsonArray files = playlist.get_array( "files" );
         while( files.has_more() ) {
             JsonObject entry = files.next_object();
             const music_playlist::entry e{ entry.get_string( "file" ),  entry.get_int( "volume" ) };
             playlist_to_load.entries.push_back( e );
         }
 
         playlists[playlist_id] = std::move( playlist_to_load );
     }
 }
 
 // Returns a random sound effect matching given id and variant or `nullptr` if there is no
 // matching sound effect.
 const sound_effect* find_random_effect( const id_and_variant &id_variants_pair )
 {
     const auto iter = sound_effects_p.find( id_variants_pair );
     if( iter == sound_effects_p.end() ) {
         return nullptr;
     }
-    const auto &vector = iter->second;
-    if( vector.empty() ) {
-        return nullptr;
-    }
-    return &vector[rng( 0, vector.size() - 1 )];
+	return random_entry( iter->second );
 }
 // Same as above, but with fallback to "default" variant. May still return `nullptr`
 const sound_effect* find_random_effect( const std::string &id, const std::string& variant )
 {
     const auto eff = find_random_effect( id_and_variant( id, variant ) );
     if( eff != nullptr ) {
         return eff;
     }
     return find_random_effect( id_and_variant( id, "default" ) );
 }
 
 // Contains the chunks that have been dynamically created via do_pitch_shift. It is used to
 // distinguish between dynamically created chunks and static chunks (the later must not be freed).
 std::set<Mix_Chunk*> dynamic_chunks;
 // Deletes the dynamically created chunk (if such a chunk had been played).
 void cleanup_when_channel_finished( int channel )
 {
     Mix_Chunk *chunk = Mix_GetChunk( channel );
     const auto iter = dynamic_chunks.find( chunk );
     if( iter != dynamic_chunks.end() ) {
         dynamic_chunks.erase( iter );
         free( chunk->abuf );
         free( chunk );
     }
 }
 
 Mix_Chunk *do_pitch_shift( Mix_Chunk *s, float pitch ) {
     Mix_Chunk *result;
     Uint32 s_in = s->alen / 4;
     Uint32 s_out = ( Uint32 )( ( float )s_in * pitch );


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

	return random_entry( iter->second );
}
// Same as above, but with fallback to "default" variant. May still return `nullptr`
const sound_effect* find_random_effect( const std::string &id, const std::string& variant )
{
    const auto eff = find_random_effect( id_and_variant( id, variant ) );
    if( eff != nullptr ) {
        return eff;
    }

```

### The later fix (c66bc72ad5715abe33f81a99ae6d92a716368d1c, 8 days later): Fix build regression
```
c66bc72ad5715abe33f81a99ae6d92a716368d1c
2018-04-21
Fix build regression



diff --git a/src/sdltiles.cpp b/src/sdltiles.cpp
index c147e7a6be..e6fb60c41e 100644
--- a/src/sdltiles.cpp
+++ b/src/sdltiles.cpp
@@ -2116,11 +2116,11 @@ const sound_effect* find_random_effect( const id_and_variant &id_variants_pair )
 {
     const auto iter = sound_effects_p.find( id_variants_pair );
     if( iter == sound_effects_p.end() ) {
         return nullptr;
     }
-	return random_entry( iter->second );
+	return &random_entry_ref( iter->second );
 }
 // Same as above, but with fallback to "default" variant. May still return `nullptr`
 const sound_effect* find_random_effect( const std::string &id, const std::string& variant )
 {
     const auto eff = find_random_effect( id_and_variant( id, variant ) );

```


## base: 6a99d56:ui.cpp

commit 6a99d5629deae38620748528bf4b3ec65544290b (2013-06-10): ui.* now conforms to cataclysmic indentation and spacing convention
file: ui.cpp

### The change
```
diff --git a/ui.cpp b/ui.cpp
index f0dac95767..bbf7c561f4 100644
--- a/ui.cpp
+++ b/ui.cpp
@@ -1,220 +1,258 @@
 #include "ui.h"
 #include "output.h"
 #include <sstream>
 #include <stdlib.h>
 #include "cursesdef.h"
 #ifdef debuguimenu
 #define dprint(a,...)      mvprintw(a,0,__VA_ARGS__)
 #else
 #define dprint(a,...)      void()
 #endif
- 
+
 uimenu::uimenu() {
-  init();
+    init();
 }
 
-uimenu::uimenu(bool cancancel, const char * mes, ...) { // here we emulate the old int ret=menu(bool, "header", "option1", "option2", ...); 
-   init();
-   va_list ap;
-   va_start(ap, mes);
-   char* tmp;
-   bool done = false;
-   int i=0;
-   text=mes;
-   shift_retval=1;
-   return_invalid=cancancel;
-   while (!done) {
-     tmp = va_arg(ap, char*);
-     if (tmp != NULL) {
-       std::string strtmp = tmp;
-       entries.push_back(uimenu_entry(i, true, -1,strtmp ));
-     } else {
-       done = true;
-     }
-     i++;
-   }
-   query();
-   
+uimenu::uimenu(bool cancancel, const char *mes, ...) {  // here we emulate the old int ret=menu(bool, "header", "option1", "option2", ...);
+    init();
+    va_list ap;
+    va_start(ap, mes);
+    char *tmp;
+    bool done = false;
+    int i = 0;
+    text = mes;
+    shift_retval = 1;
+    return_invalid = cancancel;
+    while (!done) {
+        tmp = va_arg(ap, char *);
+        if (tmp != NULL) {
+            std::string strtmp = tmp;
+            entries.push_back(uimenu_entry(i, true, -1, strtmp ));
+        } else {
+            done = true;
+        }
+        i++;
+    }
+    query();
 }
 
 uimenu::uimenu(bool cancelable, const char *mes, std::vector<std::string> options) { // exact usage as menu_vec
     init();
     if (options.size() == 0) {
         debugmsg("0-length menu (\"%s\")", mes);
         ret = -1;
     } else {
-        text=mes;
-        shift_retval=1;
-        return_invalid=cancelable;
-        
+        text = mes;
+        shift_retval = 1;
+        return_invalid = cancelable;
+
         for (int i = 0; i < options.size(); i++) {
             entries.push_back(uimenu_entry(i, true, -1, options[i] ));
         }
         query();
     }
 }
 
 uimenu::uimenu(int startx, int width, int starty, std::string title, std::vector<uimenu_entry> ents) { // another quick convenience coonstructor
-   init();
-   w_x=startx; w_y=starty; w_width=width;
-   text=title;
-   entries=ents;
-   query();
-   //dprint(2,"const: ret=%d w_x=%d w_y=%d w_width=%d w_height=%d, text=%s",ret,w_x,w_y,w_width,w_height, text.c_str() );
+    init();
+    w_x = startx;
+    w_y = starty;
+    w_width = width;
+    text = title;
+    entries = ents;
+    query();
+    //dprint(2,"const: ret=%d w_x=%d w_y=%d w_width=%d w_height=%d, text=%s",ret,w_x,w_y,w_width,w_height, text.c_str() );
 }
 
 uimenu::operator int() const {
-  int r=ret+shift_retval;
-  return r;
+    int r = ret + shift_retval;
+    return r;
 }
 
 void uimenu::init() {
-  w_x=-1;                // starting position
-  w_y=-1;                // -1 = auto center
-  w_width=-1;            // -1 = autocalculate based on largest entry
-  w_height=-1;           // -1 = autocalculate based on number of entries // fixme: scrolling list with offset 
-  ret=UIMENU_INVALID;    // return this unless a valid selection is made ( -1024 )
-  text="-undefined-";    // header text
-  keypress=0;            // last keypress from (int)getch()
-  window=NULL;           // our window
-  keymap.clear();        // keymap[int] == index, for entries[index]
-  selected=0;            // current highlight, for entries[index]
-  entries.clear();       // uimenu_entry(int returnval, bool enabled, int keycode, std::string text, ...todo submenu stuff)
-  started=false;         // set to true when width and key calculations are done, and window is generated.
-  pad_left=0;            // make a blank space to the left
-  pad_right=0;           // or right
-  border=true;           // todo: always true
-  border_color=c_magenta; // border color
-  text_color=c_ltgray;    // text color
-  hilight_color=h_white;  // highlight for up/down selection bar
-  hotkey_color=c_ltgreen; // hotkey text to the right of menu entry's text
-  disabled_color=c_dkgray; // disabled menu entry
-  return_invalid=false;    // return 0-(int)invalidKeyCode
-  hilight_full=true;       // render hilight_color background over the entire line (minus padding)
-  hilight_disabled=false;  // if false, hitting 'down' onto a disabled entry will advance downward to the first enabled entry
-  shift_retval=0;          // for legacy menu/vec_menu
+    w_x = -1;              // starting position
+    w_y = -1;              // -1 = auto center
+    w_width = -1;          // -1 = autocalculate based on largest entry
+    w_height = -1;         // -1 = autocalculate based on number of entries // fixme: scrolling list with offset
+    ret = UIMENU_INVALID;  // return this unless a valid selection is made ( -1024 )
+    text = "-undefined-";  // header text
+    keypress = 0;          // last keypress from (int)getch()
+    window = NULL;         // our window
+    keymap.clear();        // keymap[int] == index, for entries[index]
+    selected = 0;          // current highlight, for entries[index]
+    entries.clear();       // uimenu_entry(int returnval, bool enabled, int keycode, std::string text, ...todo submenu stuff)
+    started = false;       // set to true when width and key calculations are done, and window is generated.
+    pad_left = 0;          // make a blank space to the left
+    pad_right = 0;         // or right
+    border = true;         // todo: always true
+    border_color = c_magenta; // border color
+    text_color = c_ltgray;  // text color
+    hilight_color = h_white; // highlight for up/down selection bar
+    hotkey_color = c_ltgreen; // hotkey text to the right of menu entry's text
+    disabled_color = c_dkgray; // disabled menu entry
+    return_invalid = false;  // return 0-(int)invalidKeyCode
+    hilight_full = true;     // render hilight_color background over the entire line (minus padding)
+    hilight_disabled = false; // if false, hitting 'down' onto a disabled entry will advance downward to the first enabled entry
+    shift_retval = 0;        // for legacy menu/vec_menu
 }
 
 void uimenu::show() {
-   if (!started) {
-     bool w_auto = (w_width == -1);
-     if ( w_auto ) w_width = text.size()+4;
-     bool h_auto = (w_height == -1);
-     if ( h_auto ) w_height = 4;
-     std::vector<int> autoassign;
-     autoassign.clear();
-     int pad=pad_left+pad_right+2;
-     for ( int i = 0; i < entries.size(); i++ ) {
-       if(entries[ i ].enabled) {
-         if( entries[ i ].hotkey > 0 ) {
-           keymap[ entries[ i ].hotkey ]=i;
-         } else if ( entries[ i ].hotkey == -1 ) {
-           autoassign.push_back(i);
-         }
-         if ( entries[ i ].retval == -1 ) entries[ i ].retval = i;
-         if ( w_auto && w_width < entries[ i ].txt.size() + pad + 4 ) w_width = entries[ i ].txt.size() + pad + 4;
-       } else {
-         if ( w_auto && w_width < entries[ i ].txt.size() + pad + 4 ) w_width = entries[ i ].txt.size() + pad + 4; // todo: or +5 if header
-       }
-     }
-     if ( autoassign.size() > 0 ) {
-       for ( int a = 0; a < autoassign.size(); a++ ) {
-         int palloc = autoassign[ a ];
-         if ( palloc < 9 ) {
-           entries[  palloc ].hotkey=palloc+49; // 1-9;
-         } else if ( palloc == 9 ) {
-           entries[  palloc ].hotkey=palloc+39; // 0;
-         } else if ( palloc < 36 ) {
-           entries[  palloc ].hotkey=palloc+87; // a-z
-         } else if ( palloc < 61 ) {
-           entries[ palloc ].hotkey=palloc+29; // A-Z
-         }
-         if ( palloc < 61 ) {
-           keymap[ entries[ palloc ].hotkey ]=palloc;
-         }
-       }
-     }
+    if (!started) {
+        bool w_auto = (w_width == -1);
+        if ( w_auto ) {
+            w_width = text.size() + 4;
+        }
+        bool h_auto = (w_height == -1);
+        if ( h_auto ) {
+            w_height = 4;
+        }
+        std::vector<int> autoassign;
+        autoassign.clear();
+        int pad = pad_left + pad_right + 2;
+        for ( int i = 0; i < entries.size(); i++ ) {
+            if(entries[ i ].enabled) {
+                if( entries[ i ].hotkey > 0 ) {
+                    keymap[ entries[ i ].hotkey ] = i;
+                } else if ( entries[ i ].hotkey == -1 ) {
+                    autoassign.push_back(i);
+                }
+                if ( entries[ i ].retval == -1 ) {
+                    entries[ i ].retval = i;
+                }
+                if ( w_auto && w_width < entries[ i ].txt.size() + pad + 4 ) {
+                    w_width = entries[ i ].txt.size() + pad + 4;
+                }
+            } else {
+                if ( w_auto && w_width < entries[ i ].txt.size() + pad + 4 ) {
+                    w_width = entries[ i ].txt.size() + pad + 4;    // todo: or +5 if header
+                }
+            }
+        }
+        if ( autoassign.size() > 0 ) {
+            for ( int a = 0; a < autoassign.size(); a++ ) {
+                int palloc = autoassign[ a ];
+                if ( palloc < 9 ) {
+                    entries[ palloc ].hotkey = palloc + 49; // 1-9;
+                } else if ( palloc == 9 ) {
+                    entries[ palloc ].hotkey = palloc + 39; // 0;
+                } else if ( palloc < 36 ) {
+                    entries[ palloc ].hotkey = palloc + 87; // a-z
+                } else if ( palloc < 61 ) {
+                    entries[ palloc ].hotkey = palloc + 29; // A-Z
+                }
+                if ( palloc < 61 ) {
+                    keymap[ entries[ palloc ].hotkey ] = palloc;
+                }
+            }
+        }
+
+        if (h_auto) {
+            w_height = 3 + entries.size();
+        }
 
-     if (h_auto) w_height = 3 + entries.size();
+        if (w_auto && w_width > TERMX) {
+            w_width = TERMX;
+        }
+        if (h_auto && w_height > TERMY) {
+            w_height = TERMY;
+        }
 
-     if (w_auto && w_width > TERMX) w_width=TERMX;
-     if (h_auto && w_height > TERMY) w_height=TERMY;
+        if (w_x == -1) {
+            w_x = int((TERMX - w_width) / 2);
+        }
+        if (w_y == -1) {
+            w_y = int((TERMY - w_height) / 2);
+        }
 
-     if (w_x == -1) w_x = int((TERMX-w_width)/2);
-     if (w_y == -1) w_y = int((TERMY-w_height)/2);
-     
-     window=newwin(w_height, w_width, w_y, w_x);
-     werase(window);
-     wattron(window, border_color);
-     wborder(window, LINE_XOXO, LINE_XOXO, LINE_OXOX, LINE_OXOX,
-       LINE_OXXO, LINE_OOXX, LINE_XXOO, LINE_XOOX );
-     wattroff(window, border_color);
-     started=true;
-   }
-   std::string padspaces=std::string(w_width-2-pad_left-pad_right, ' ');
-   mvwprintz(window,1,2,text_color,"%s",text.c_str());
-   int estart=2; // todo fold text + get offset
-   for ( int i = 0; i < entries.size(); i++ ) {
-     nc_color co = ( i == selected ? hilight_color : ( entries[ i ].enabled ? text_color : disabled_color ) );
-     if ( hilight_full ) {
-       mvwprintz(window,estart+i,pad_left+1, co ,"%s",padspaces.c_str());
-     }
-     if(entries[ i ].enabled && entries[ i ].hotkey > 33 && entries[ i ].hotkey < 126 ) {
-       mvwprintz(window,estart+i,pad_left+2,( i == selected ? hilight_color : hotkey_color ) ,"%c",entries[ i ].hotkey);
-     }
-     mvwprintz(window,estart+i,pad_left+4,co,"%s",entries[ i ].txt.c_str() );
-     
-   }
-   wrefresh(window);
+        window = newwin(w_height, w_width, w_y, w_x);
+        werase(window);
+        wattron(window, border_color);
+        wborder(window, LINE_XOXO, LINE_XOXO, LINE_OXOX, LINE_OXOX,
+                LINE_OXXO, LINE_OOXX, LINE_XXOO, LINE_XOOX );
+        wattroff(window, border_color);
+        started = true;
+    }
+    std::string padspaces = std::string(w_width - 2 - pad_left - pad_right, ' ');
+    mvwprintz(window, 1, 2, text_color, "%s", text.c_str());
+    int estart = 2; // todo fold text + get offset
+    for ( int i = 0; i < entries.size(); i++ ) {
+        nc_color co = ( i == selected ? hilight_color : ( entries[ i ].enabled ? text_color : disabled_color ) );
+        if ( hilight_full ) {
+            mvwprintz(window, estart + i, pad_left + 1, co , "%s", padspaces.c_str());
+        }
+        if(entries[ i ].enabled && entries[ i ].hotkey > 33 && entries[ i ].hotkey < 126 ) {
+            mvwprintz(window, estart + i, pad_left + 2, ( i == selected ? hilight_color : hotkey_color ) , "%c", entries[ i ].hotkey);
+        }
+        mvwprintz(window, estart + i, pad_left + 4, co, "%s", entries[ i ].txt.c_str() );
+    }
+    wrefresh(window);
 }
 
 void uimenu::query(bool loop) {
-  keypress=0;
-  if ( entries.size() < 1 ) return;
-  //int last_selected = selected;
-  int startret=ret;
-  do {
-    show();
-    keypress=getch();
-    if ( keypress == KEY_UP ) {
-      selected--;
-      int iter = ( hilight_disabled ? 1 : entries.size() );
-      while ( iter > 0 ) {
-        iter--;
-        if( selected < 0 ) selected = entries.size() - 1;
-        if ( entries[ selected ].enabled == false ) { selected--; } else { iter=0; }
-      }
-      // todo: scroll_callback(this, selected, last_selected );
-    } else if ( keypress == KEY_DOWN ) {
-      selected++;
-      int iter=entries.size();
-      if ( hilight_disabled==true ) iter=1;
-      while ( iter > 0 ) {
-        iter--;
-        if( selected >= entries.size() ) selected=0; 
-        if ( entries[ selected ].enabled == false ) { selected++; } else { iter=0; }
-      }
-      // todo: scroll_callback(this, selected, last_selected );
-    } else if ( keypress == '\n' || keypress == KEY_ENTER || keymap.find(keypress) != keymap.end() ) {
-      if ( keymap.find(keypress) != keymap.end() ) { //!( keypress == '\n' || keypress == KEY_RIGHT || keypress == KEY_ENTER) ) {
-        selected=keymap[ keypress ];
-      }
-      if( entries[ selected ].enabled ) {
-        ret = entries[ selected ].retval; // valid
-      } else if ( return_invalid ) {
-        ret = 0 - entries[ selected ].retval; // disabled
-      }
-    } else {
-      if ( return_invalid ) { ret = -1; }
+    keypress = 0;
+    if ( entries.size() < 1 ) {
+        return;
     }
-  } while ( loop & (ret == startret ) );
+    //int last_selected = selected;
+    int startret = ret;
+    do {
+        show();
+        keypress = getch();
+        if ( keypress == KEY_UP ) {
+            selected--;
+            int iter = ( hilight_disabled ? 1 : entries.size() );
+            while ( iter > 0 ) {
+                iter--;
+                if( selected < 0 ) {
+                    selected = entries.size() - 1;
+                }
+                if ( entries[ selected ].enabled == false ) {
+                    selected--;
+                } else {
+                    iter = 0;
+                }
+            }
+            // todo: scroll_callback(this, selected, last_selected );
+        } else if ( keypress == KEY_DOWN ) {
+            selected++;
+            int iter = entries.size();
+            if ( hilight_disabled == true ) {
+                iter = 1;
+            }
+            while ( iter > 0 ) {
+                iter--;
+                if( selected >= entries.size() ) {
+                    selected = 0;
+                }
+                if ( entries[ selected ].enabled == false ) {
+                    selected++;
+                } else {
+                    iter = 0;
+                }
+            }
+            // todo: scroll_callback(this, selected, last_selected );
+        } else if ( keypress == '\n' || keypress == KEY_ENTER || keymap.find(keypress) != keymap.end() ) {
+            if ( keymap.find(keypress) != keymap.end() ) { //!( keypress == '\n' || keypress == KEY_RIGHT || keypress == KEY_ENTER) ) {
+                selected = keymap[ keypress ];
+            }
+            if( entries[ selected ].enabled ) {
+                ret = entries[ selected ].retval; // valid
+            } else if ( return_invalid ) {
+                ret = 0 - entries[ selected ].retval; // disabled
+            }
+        } else {
+            if ( return_invalid ) {
+                ret = -1;
+            }
+        }
+    } while ( loop & (ret == startret ) );
 }
 
 uimenu::~uimenu() {
-  //dprint(3,"death: ret=%d, w_x=%d, w_y=%d, w_width=%d, w_height=%d", ret, w_x, w_y, w_width, w_height );
-  werase(window);
-  wrefresh(window);
-  delwin(window);
-  window=NULL;
-  init();
+    //dprint(3,"death: ret=%d, w_x=%d, w_y=%d, w_width=%d, w_height=%d", ret, w_x, w_y, w_width, w_height );
+    werase(window);
+    wrefresh(window);
+    delwin(window);
+    window = NULL;
+    init();
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

uimenu::operator int() const {
    int r = ret + shift_retval;
    return r;
}

```

### The later fix (9b058378bf879dcca9f21514bf13c08fd6e80e7a, 22 days later): Bug fix.
```
9b058378bf879dcca9f21514bf13c08fd6e80e7a
2013-07-02
Bug fix.



diff --git a/ui.cpp b/ui.cpp
index ed95a2b360..af117b8fdf 100644
--- a/ui.cpp
+++ b/ui.cpp
@@ -1,6 +1,7 @@
 #include "ui.h"
+#include "catacharset.h"
 #include "output.h"
 #include <sstream>
 #include <stdlib.h>
 #include "cursesdef.h"
 #ifdef debuguimenu
@@ -15,11 +16,14 @@
 
 
 int getfoldedwidth (std::vector<std::string> foldedstring) {
     int ret=0;
     for ( int i=0; i < foldedstring.size() ; i++ ) {
-        if ( foldedstring[i].size() > ret ) ret=foldedstring[i].size();
+		int width = utf8_width(foldedstring[i].c_str());
+        if ( width > ret ) {
+			ret=width;
+		}
     }
     return ret;
 }
 ////////////////////////////////////
 uimenu::uimenu() {
@@ -133,25 +137,26 @@ void uimenu::show() {
 
         std::vector<int> autoassign;
         autoassign.clear();
         int pad = pad_left + pad_right + 2;
         for ( int i = 0; i < entries.size(); i++ ) {
+			int txtwidth = utf8_width(entries[ i ].txt.c_str());
             if(entries[ i ].enabled) {
                 if( entries[ i ].hotkey > 0 ) {
                     keymap[ entries[ i ].hotkey ] = i;
                 } else if ( entries[ i ].hotkey == -1 ) {
                     autoassign.push_back(i);
                 }
                 if ( entries[ i ].retval == -1 ) {
                     entries[ i ].retval = i;
                 }
-                if ( w_auto && w_width < entries[ i ].txt.size() + pad + 4 ) {
-                    w_width = entries[ i ].txt.size() + pad + 4;
+                if ( w_auto && w_width < txtwidth + pad + 4 ) {
+                    w_width = txtwidth + pad + 4;
                 }
             } else {
-                if ( w_auto && w_width < entries[ i ].txt.size() + pad + 4 ) {
-                    w_width = entries[ i ].txt.size() + pad + 4;    // todo: or +5 if header
+                if ( w_auto && w_width < txtwidth + pad + 4 ) {
+                    w_width = txtwidth + pad + 4;    // todo: or +5 if header
                 }
             }
         }
         if ( autoassign.size() > 0 ) {
             for ( int a = 0; a < autoassign.size(); a++ ) {
@@ -174,16 +179,17 @@ void uimenu::show() {
         if (w_auto && w_width > TERMX) {
             w_width = TERMX;
         }
 
         if(text.size() > 0 ) {
+			int twidth = utf8_width(text.c_str());
             if ( textwidth == -1 ) {
                 if ( w_autofold || !w_auto ) {
                    realtextwidth = w_width - 4;
                 } else {
-                   realtextwidth = text.size();
-                   if ( text.size() + 4 > w_width ) {
+                   realtextwidth = twidth;
+                   if ( twidth + 4 > w_width ) {
                        if ( realtextwidth + 4 > TERMX ) {
                            realtextwidth = TERMX - 4;
                        }
                        w_width = realtextwidth + 4;
                    }

```


## base: e09248d:iexamine.cpp

commit e09248d91af9d5ab0a707a2afa62de4b2d02be8b (2015-10-12): Fix plural from of jump message
file: src/iexamine.cpp

### The change
```
diff --git a/src/iexamine.cpp b/src/iexamine.cpp
index b85b972f29..b1591b76de 100644
--- a/src/iexamine.cpp
+++ b/src/iexamine.cpp
@@ -3206,61 +3206,64 @@ void iexamine::pay_gas(player *p, map *m, const tripoint &examp)
 }
 
 void iexamine::climb_down( player *p, map *m, const tripoint &examp )
 {
     if( !m->has_zlevels() ) {
         // No climbing down in 2D mode
         return;
     }
 
     if( !m->valid_move( p->pos(), examp, false, true ) ) {
         // Covered with something
         return;
     }
 
     tripoint where = examp;
     tripoint below = examp;
     below.z--;
     while( m->valid_move( where, below, false, true ) ) {
         where.z--;
         below.z--;
     }
 
     const int height = examp.z - where.z;
     if( height == 0 ) {
         p->add_msg_if_player( _("You can't climb down there") );
         return;
     }
 
     const int climb_cost = p->climbing_cost( where, examp );
     const auto fall_mod = p->fall_damage_mod();
-    if( height > 1 && !query_yn( _("Looks like %d stories. Jump down?"), height ) ) {
+    std::string query_str = ngettext("Looks like %d storey. Jump down?",
+                                     "Looks like %d stories. Jump down?",
+                                     height);
+    if( height > 1 && !query_yn(query_str, height) ) {
         return;
     } else if( height == 1 ) {
         std::string query;
         if( climb_cost <= 0 && fall_mod > 0.8 ) {
             query = _("You probably won't be able to get up and jumping down may hurt. Jump?");
         } else if( climb_cost <= 0 ) {
             query = _("You probably won't be able to get back up. Climb down?");
         } else if( climb_cost < 200 ) {
             query = _("You should be able to climb back up easily if you climb down there. Climb down?");
         } else {
             query = _("You may have problems climbing back up. Climb down?");
         }
 
         if( !query_yn( query.c_str() ) ) {
             return;
         }
     }
 
     p->moves -= 100 + 100 * fall_mod;
     p->setpos( examp );
     if( climb_cost > 0 || rng_float( 0.8, 1.0 ) > fall_mod ) {
         // One tile of falling less (possibly zero)
         g->vertical_move( -1, true );
     }
 
     m->creature_on_trap( *p );
 }
 
 /**
 * Given then name of one of the above functions, returns the matching function

```

### The later fix (79c73563de5b6cb982cae1246ae5dfd7ca7d7691, 0 days later): fix
```
79c73563de5b6cb982cae1246ae5dfd7ca7d7691
2015-10-12
fix



diff --git a/src/iexamine.cpp b/src/iexamine.cpp
index b1591b76de..ef82ef4ca9 100644
--- a/src/iexamine.cpp
+++ b/src/iexamine.cpp
@@ -3234,11 +3234,11 @@ void iexamine::climb_down( player *p, map *m, const tripoint &examp )
     const int climb_cost = p->climbing_cost( where, examp );
     const auto fall_mod = p->fall_damage_mod();
     std::string query_str = ngettext("Looks like %d storey. Jump down?",
                                      "Looks like %d stories. Jump down?",
                                      height);
-    if( height > 1 && !query_yn(query_str, height) ) {
+    if( height > 1 && !query_yn(query_str.c_str(), height) ) {
         return;
     } else if( height == 1 ) {
         std::string query;
         if( climb_cost <= 0 && fall_mod > 0.8 ) {
             query = _("You probably won't be able to get up and jumping down may hurt. Jump?");

```


## base: cafb907:mapgendata.cpp

commit cafb907434c9b097f0e9979ce8ceede9240bb320 (2021-09-26): Set neighbours according to oter rotation
file: src/mapgendata.cpp

### The change
```
diff --git a/src/mapgendata.cpp b/src/mapgendata.cpp
index d5bd3f5676..cacdacd8aa 100644
--- a/src/mapgendata.cpp
+++ b/src/mapgendata.cpp
@@ -1,93 +1,101 @@
 #include "mapgendata.h"
 
 #include "all_enum_values.h"
 #include "debug.h"
 #include "json.h"
 #include "map.h"
 #include "mapdata.h"
 #include "omdata.h"
 #include "overmapbuffer.h"
 #include "point.h"
 #include "regional_settings.h"
 
 void mapgen_arguments::merge( const mapgen_arguments &other )
 {
     for( const std::pair<const std::string, cata_variant> &p : other.map ) {
         map[p.first] = p.second;
     }
 }
 
 void mapgen_arguments::serialize( JsonOut &jo ) const
 {
     jo.write( map );
 }
 
 void mapgen_arguments::deserialize( const JsonValue &ji )
 {
     ji.read( map, true );
 }
 
-mapgendata::mapgendata( oter_id north, oter_id east, oter_id south, oter_id west,
-                        oter_id northeast, oter_id southeast, oter_id southwest, oter_id northwest,
-                        oter_id up, oter_id down, int z, const regional_settings &rsettings,
-                        map &mp, const oter_id &terrain_type, const mapgen_arguments &args,
-                        const float density, const time_point &when,
-                        ::mission *const miss )
-    : terrain_type_( terrain_type ), density_( density ), when_( when ), mission_( miss )
-    , zlevel_( z ), mapgen_args_( args )
-    , t_nesw{ north, east, south, west, northeast, southeast, southwest, northwest }
-    , t_above( up )
-    , t_below( down )
-    , region( rsettings )
+static const regional_settings dummy_regional_settings;
+
+mapgendata::mapgendata( map &mp, dummy_settings_t )
+    : density_( 0 )
+    , when_( calendar::turn )
+    , mission_( nullptr )
+    , zlevel_( 0 )
+    , region( dummy_regional_settings )
     , m( mp )
     , default_groundcover( region.default_groundcover )
 {
+    oter_id any = oter_id( "field" );
+    t_above = t_below = terrain_type_ = any;
+    std::fill( std::begin( t_nesw ), std::end( t_nesw ), any );
 }
 
-mapgendata::mapgendata( const tripoint_abs_omt &over, map &m, const float density,
+mapgendata::mapgendata( const tripoint_abs_omt &over, map &mp, const float density,
                         const time_point &when, ::mission *const miss )
-// NOLINTNEXTLINE( cata-unsequenced-calls )
-    : mapgendata( overmap_buffer.ter( over + tripoint_north ),
-                  overmap_buffer.ter( over + tripoint_east ),
-                  overmap_buffer.ter( over + tripoint_south ),
-                  overmap_buffer.ter( over + tripoint_west ),
-                  overmap_buffer.ter( over + tripoint_north_east ),
-                  overmap_buffer.ter( over + tripoint_south_east ),
-                  overmap_buffer.ter( over + tripoint_south_west ),
-                  overmap_buffer.ter( over + tripoint_north_west ),
-                  overmap_buffer.ter( over + tripoint_above ),
-                  overmap_buffer.ter( over + tripoint_below ),
-                  over.z(), overmap_buffer.get_settings( over ), m,
-                  overmap_buffer.ter( over ), mapgen_arguments(), density,
-                  when, miss )
+    : terrain_type_( overmap_buffer.ter( over ) )
+    , density_( density )
+    , when_( when )
+    , mission_( miss )
+    , zlevel_( over.z() )
+    , t_above( overmap_buffer.ter( over + tripoint_above ) )
+    , t_below( overmap_buffer.ter( over + tripoint_below ) )
+    , region( overmap_buffer.get_settings( over ) )
+    , m( mp )
+    , default_groundcover( region.default_groundcover )
 {
+    int rotation = terrain_type_->get_rotation();
+    auto set_neighbour = [&]( int index, direction dir ) {
+        t_nesw[index] =
+            overmap_buffer.ter( over + displace( dir ).rotate( rotation ) );
+    };
+    set_neighbour( 0, direction::NORTH );
+    set_neighbour( 1, direction::EAST );
+    set_neighbour( 2, direction::SOUTH );
+    set_neighbour( 3, direction::WEST );
+    set_neighbour( 4, direction::NORTHEAST );
+    set_neighbour( 5, direction::SOUTHEAST );
+    set_neighbour( 6, direction::SOUTHWEST );
+    set_neighbour( 7, direction::NORTHWEST );
     if( cata::optional<mapgen_arguments> *maybe_args = overmap_buffer.mapgen_args( over ) ) {
         if( *maybe_args ) {
             mapgen_args_ = **maybe_args;
         } else {
             // We are the first omt from this overmap_special to be generated,
             // so now is the time to generate the arguments
             if( cata::optional<overmap_special_id> s = overmap_buffer.overmap_special_at( over ) ) {
                 const overmap_special &special = **s;
                 *maybe_args = special.get_args( *this );
                 mapgen_args_ = **maybe_args;
             } else {
                 debugmsg( "mapgen params expected but no overmap special found for terrain %s",
                           terrain_type_.id().str() );
             }
         }
     }
     for( cube_direction dir : all_enum_values<cube_direction>() ) {
         if( std::string *join = overmap_buffer.join_used_at( { over, dir } ) ) {
             joins.emplace( dir, *join );
         }
     }
 }
 
 mapgendata::mapgendata( const mapgendata &other, const oter_id &other_id ) : mapgendata( other )
 {
     terrain_type_ = other_id;
 }
 
 mapgendata::mapgendata( const mapgendata &other,
                         const mapgen_arguments &mapgen_args ) :


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : density_( 0 )
    , when_( calendar::turn )
    , mission_( nullptr )
    , zlevel_( 0 )
    , region( dummy_regional_settings )
    , m( mp )
    , default_groundcover( region.default_groundcover )
{
    oter_id any = oter_id( "field" );
    t_above = t_below = terrain_type_ = any;
    std::fill( std::begin( t_nesw ), std::end( t_nesw ), any );
}

    : terrain_type_( overmap_buffer.ter( over ) )
    , density_( density )
    , when_( when )
    , mission_( miss )
    , zlevel_( over.z() )
    , t_above( overmap_buffer.ter( over + tripoint_above ) )
    , t_below( overmap_buffer.ter( over + tripoint_below ) )
    , region( overmap_buffer.get_settings( over ) )
    , m( mp )
    , default_groundcover( region.default_groundcover )
{
    int rotation = terrain_type_->get_rotation();
    auto set_neighbour = [&]( int index, direction dir ) {
        t_nesw[index] =
            overmap_buffer.ter( over + displace( dir ).rotate( rotation ) );
    };
    set_neighbour( 0, direction::NORTH );
    set_neighbour( 1, direction::EAST );
    set_neighbour( 2, direction::SOUTH );
    set_neighbour( 3, direction::WEST );
    set_neighbour( 4, direction::NORTHEAST );
    set_neighbour( 5, direction::SOUTHEAST );
    set_neighbour( 6, direction::SOUTHWEST );
    set_neighbour( 7, direction::NORTHWEST );
    if( cata::optional<mapgen_arguments> *maybe_args = overmap_buffer.mapgen_args( over ) ) {
        if( *maybe_args ) {
            mapgen_args_ = **maybe_args;
        } else {
            // We are the first omt from this overmap_special to be generated,
            // so now is the time to generate the arguments
            if( cata::optional<overmap_special_id> s = overmap_buffer.overmap_special_at( over ) ) {
                const overmap_special &special = **s;
                *maybe_args = special.get_args( *this );
                mapgen_args_ = **maybe_args;
            } else {
                debugmsg( "mapgen params expected but no overmap special found for terrain %s",
                          terrain_type_.id().str() );
            }
        }
    }
    for( cube_direction dir : all_enum_values<cube_direction>() ) {
        if( std::string *join = overmap_buffer.join_used_at( { over, dir } ) ) {
            joins.emplace( dir, *join );
        }
    }
}

```

### The later fix (63d0034c951ce26ee13524875e8135ebc7e25e9a, 11 days later): Fix road mapgen to check the correct neighbours
```
63d0034c951ce26ee13524875e8135ebc7e25e9a
2021-10-07
Fix road mapgen to check the correct neighbours

The changes in #51913 altered how neighbours were entered into the
mapgendata context.  For JSON mapgen this fixed issues, but for
hardcoded mapgen it could break things.

In particular, for road mapgen it caused problems.

Add a new flag to allow specific oter_ts to opt out of this new
behaviour, and apply it to roads.


diff --git a/src/mapgendata.cpp b/src/mapgendata.cpp
index dd49d59e7d..e7cffa143b 100644
--- a/src/mapgendata.cpp
+++ b/src/mapgendata.cpp
@@ -54,11 +54,12 @@ mapgendata::mapgendata( const tripoint_abs_omt &over, map &mp, const float densi
     , t_below( overmap_buffer.ter( over + tripoint_below ) )
     , region( overmap_buffer.get_settings( over ) )
     , m( mp )
     , default_groundcover( region.default_groundcover )
 {
-    int rotation = terrain_type_->get_rotation();
+    bool ignore_rotation = terrain_type_->has_flag( oter_flags::ignore_rotation_for_adjacency );
+    int rotation = ignore_rotation ? 0 : terrain_type_->get_rotation();
     auto set_neighbour = [&]( int index, direction dir ) {
         t_nesw[index] =
             overmap_buffer.ter( over + displace( dir ).rotate( rotation ) );
     };
     set_neighbour( 0, direction::NORTH );

```


## base: d5d497a:monster.cpp

commit d5d497a61c4ad91f7fa06d42763b85ea38f9b7f8 (2019-05-12): Hallucinatory NPC (#28157)
file: src/monster.cpp

### The change
```
diff --git a/src/monster.cpp b/src/monster.cpp
index a3c502c9f0..e1ca6c970b 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -893,60 +893,63 @@ Creature::Attitude monster::attitude_to( const Creature &other ) const
             case MATT_FPASSIVE:
             case MATT_FLEE:
             case MATT_IGNORE:
             case MATT_FOLLOW:
                 return A_NEUTRAL;
             case MATT_ATTACK:
                 return A_HOSTILE;
             case MATT_NULL:
             case NUM_MONSTER_ATTITUDES:
                 break;
         }
     }
     // Should not happen!, creature should be either player or monster
     return A_NEUTRAL;
 }
 
 monster_attitude monster::attitude( const Character *u ) const
 {
     if( friendly != 0 ) {
         if( has_effect( effect_docile ) ) {
             return MATT_FPASSIVE;
         }
         if( u == &g->u ) {
             return MATT_FRIEND;
         }
         // Zombies don't understand not attacking NPCs, but dogs and bots should.
         const npc *np = dynamic_cast< const npc * >( u );
         if( np != nullptr && np->get_attitude() != NPCATT_KILL && !type->in_species( ZOMBIE ) ) {
             return MATT_FRIEND;
         }
+        if( np->is_hallucination() ) {
+            return MATT_IGNORE;
+        }
     }
     if( effect_cache[FLEEING] ) {
         return MATT_FLEE;
     }
     if( has_effect( effect_pacified ) ) {
         return MATT_ZLAVE;
     }
 
     int effective_anger  = anger;
     int effective_morale = morale;
 
     if( u != nullptr ) {
         // Those are checked quite often, so avoiding string construction is a good idea
         static const string_id<monfaction> faction_bee( "bee" );
         static const trait_id pheromone_mammal( "PHEROMONE_MAMMAL" );
         static const trait_id pheromone_insect( "PHEROMONE_INSECT" );
         static const trait_id mycus_thresh( "THRESH_MYCUS" );
         static const trait_id terrifying( "TERRIFYING" );
         if( faction == faction_bee ) {
             if( u->has_trait( trait_BEE ) ) {
                 return MATT_FRIEND;
             } else if( u->has_trait( trait_FLOWERS ) ) {
                 effective_anger -= 10;
             }
         }
 
         if( type->in_species( FUNGUS ) && u->has_trait( mycus_thresh ) ) {
             return MATT_FRIEND;
         }
 

```

### The later fix (1d2255bf3855db2f9d7962f9bca8074969e26263, 0 days later): Fix missing nullptr check in monster::attitude(). (#30445)
```
1d2255bf3855db2f9d7962f9bca8074969e26263
2019-05-12
Fix missing nullptr check in monster::attitude(). (#30445)



diff --git a/src/monster.cpp b/src/monster.cpp
index e1ca6c970b..d34a846655 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -918,11 +918,11 @@ monster_attitude monster::attitude( const Character *u ) const
         // Zombies don't understand not attacking NPCs, but dogs and bots should.
         const npc *np = dynamic_cast< const npc * >( u );
         if( np != nullptr && np->get_attitude() != NPCATT_KILL && !type->in_species( ZOMBIE ) ) {
             return MATT_FRIEND;
         }
-        if( np->is_hallucination() ) {
+        if( np != nullptr && np->is_hallucination() ) {
             return MATT_IGNORE;
         }
     }
     if( effect_cache[FLEEING] ) {
         return MATT_FLEE;

```


## base: cf66dbb:player.cpp

commit cf66dbbd8d52271f23821005ac1218f997abda2b (2018-07-05): separated starvation and hunger speed penalties
file: src/player.cpp

### The change
```
diff --git a/src/player.cpp b/src/player.cpp
index 93ecaf0bbd..ce05019e2e 100644
--- a/src/player.cpp
+++ b/src/player.cpp
@@ -1710,62 +1710,65 @@ int player::hunger_speed_penalty( int hunger )
 }
 
 int player::thirst_speed_penalty( int thirst )
 {
     // We die at 1200 thirst
     // Start by dropping speed really fast, but then level it off a bit
     static const std::vector<std::pair<float, float>> thirst_thresholds = {{
             std::make_pair( 40.0f, 0.0f ),
             std::make_pair( 300.0f, -25.0f ),
             std::make_pair( 600.0f, -50.0f ),
             std::make_pair( 1200.0f, -75.0f )
         }
     };
     return ( int )multi_lerp( thirst_thresholds, thirst );
 }
 
 void player::recalc_speed_bonus()
 {
     // Minus some for weight...
     int carry_penalty = 0;
     if( weight_carried() > weight_capacity() && !has_trait( trait_id( "DEBUG_STORAGE" ) ) ) {
         carry_penalty = 25 * ( weight_carried() - weight_capacity() ) / ( weight_capacity() );
     }
     mod_speed_bonus( -carry_penalty );
 
     mod_speed_bonus( -get_pain_penalty().speed );
 
     if( get_thirst() > 40 ) {
         mod_speed_bonus( thirst_speed_penalty( get_thirst() ) );
     }
-    if( ( get_hunger() + get_starvation() ) > 100 ) {
-        mod_speed_bonus( hunger_speed_penalty( get_hunger() + get_starvation() ) );
+    if(  get_hunger() > 100 ) {
+        mod_speed_bonus( hunger_speed_penalty( get_hunger() ) );
+    }
+    if( get_starvation() > 100 ) {
+        mod_speed_bonus( hunger_speed_penalty(  get_starvation() ) );
     }
 
     for( auto maps : *effects ) {
         for( auto i : maps.second ) {
             bool reduced = resists_effect( i.second );
             mod_speed_bonus( i.second.get_mod( "SPEED", reduced ) );
         }
     }
 
     // add martial arts speed bonus
     mod_speed_bonus( mabuff_speed_bonus() );
 
     // Not sure why Sunlight Dependent is here, but OK
     // Ectothermic/COLDBLOOD4 is intended to buff folks in the Summer
     // Threshold-crossing has its charms ;-)
     if( g != nullptr ) {
         if( has_trait( trait_SUNLIGHT_DEPENDENT ) && !g->is_in_sunlight( pos() ) ) {
             mod_speed_bonus( -( g->light_level( posz() ) >= 12 ? 5 : 10 ) );
         }
         if( has_trait( trait_COLDBLOOD4 ) || ( has_trait( trait_COLDBLOOD3 ) && g->get_temperature( pos() ) < 65 ) ) {
             mod_speed_bonus( ( g->get_temperature( pos() ) - 65 ) / 2 );
         } else if( has_trait( trait_COLDBLOOD2 ) && g->get_temperature( pos() ) < 65 ) {
             mod_speed_bonus( ( g->get_temperature( pos() ) - 65 ) / 3 );
         } else if( has_trait( trait_COLDBLOOD ) && g->get_temperature( pos() ) < 65 ) {
             mod_speed_bonus( ( g->get_temperature( pos() ) - 65 ) / 5 );
         }
     }
 
     if( has_trait( trait_M_SKIN2 ) ) {
         mod_speed_bonus( -20 ); // Could be worse--you've got the armor from a (sessile!) Spire
@@ -4201,61 +4204,61 @@ void player::update_needs( int rate_multiplier )
     // Note: intentionally not in metabolic rate
     if( has_recycler ) {
         // Recycler won't help much with mutant metabolism - it is intended for human one
         hunger_rate = std::min( hunger_rate, std::max( 0.5f, hunger_rate - 0.5f ) );
         thirst_rate = std::min( thirst_rate, std::max( 0.5f, thirst_rate - 0.5f ) );
     }
 
     if( asleep && !hibernating ) {
         // Hunger and thirst advance more slowly while we sleep. This is the standard rate.
         hunger_rate *= 0.5f;
         thirst_rate *= 0.5f;
     } else if( asleep && hibernating ) {
         // Hunger and thirst advance *much* more slowly whilst we hibernate.
         hunger_rate *= (2.0f / 7.0f);
         thirst_rate *= (2.0f / 7.0f);
     }
 
     if( is_npc() ) {
         hunger_rate *= 0.25f;
         thirst_rate *= 0.25f;
     }
 
     if( !foodless && hunger_rate > 0.0f ) {
         const int rolled_hunger = divide_roll_remainder( hunger_rate * rate_multiplier, 1.0 );
         mod_hunger( rolled_hunger );
 
         // if the playing is famished, starvation increases
         if (get_hunger() >= 400) {
             mod_starvation( rolled_hunger );
         } else {
-            mod_starvation( -1 );
+            mod_starvation( rolled_hunger );
         }
     }
 
     if( !foodless && thirst_rate > 0.0f ) {
         mod_thirst( divide_roll_remainder( thirst_rate * rate_multiplier, 1.0 ) );
     }
 
     const bool wasnt_fatigued = get_fatigue() <= DEAD_TIRED;
     // Don't increase fatigue if sleeping or trying to sleep or if we're at the cap.
     if( get_fatigue() < 1050 && !asleep && !debug_ls ) {
         float fatigue_rate = get_option< float >( "PLAYER_FATIGUE_RATE" );
         fatigue_rate *= 1.0f + mutation_value( "fatigue_modifier" );
 
         if( fatigue_rate > 0.0f ) {
             mod_fatigue( divide_roll_remainder( fatigue_rate * rate_multiplier, 1.0 ) );
             if( npc_no_food && get_fatigue() > TIRED ) {
                 set_fatigue( TIRED );
             }
         }
     } else if( asleep ) {
         float recovery_rate = 1.0f + mutation_value( "fatigue_regen_modifier" );
         if( !hibernating ) {
             const int intense = sleep.is_null() ? 0 : sleep.get_intensity();
             // Accelerated recovery capped to 2x over 2 hours
             // After 16 hours of activity, equal to 7.25 hours of rest
             const int accelerated_recovery_chance = 24 - intense + 1;
             const float accelerated_recovery_rate = 1.0f / accelerated_recovery_chance;
             recovery_rate += accelerated_recovery_rate;
         }
 

```

### The later fix (f32549a9d127b876c2c8a9680b011af604a3bd81, 0 days later): fixed malnourishment behavior and display bugs
```
f32549a9d127b876c2c8a9680b011af604a3bd81
2018-07-05
fixed malnourishment behavior and display bugs



diff --git a/src/player.cpp b/src/player.cpp
index ce05019e2e..0c2c5f17ac 100644
--- a/src/player.cpp
+++ b/src/player.cpp
@@ -1735,15 +1735,12 @@ void player::recalc_speed_bonus()
     mod_speed_bonus( -get_pain_penalty().speed );
 
     if( get_thirst() > 40 ) {
         mod_speed_bonus( thirst_speed_penalty( get_thirst() ) );
     }
-    if(  get_hunger() > 100 ) {
-        mod_speed_bonus( hunger_speed_penalty( get_hunger() ) );
-    }
-    if( get_starvation() > 100 ) {
-        mod_speed_bonus( hunger_speed_penalty(  get_starvation() ) );
+    if( ( get_hunger() + get_starvation() ) > 100 ) {
+        mod_speed_bonus( hunger_speed_penalty( get_hunger() + get_starvation() ) );
     }
 
     for( auto maps : *effects ) {
         for( auto i : maps.second ) {
             bool reduced = resists_effect( i.second );
@@ -4229,11 +4226,11 @@ void player::update_needs( int rate_multiplier )
 
         // if the playing is famished, starvation increases
         if (get_hunger() >= 400) {
             mod_starvation( rolled_hunger );
         } else {
-            mod_starvation( rolled_hunger );
+            mod_starvation( -rolled_hunger );
         }
     }
 
     if( !foodless && thirst_rate > 0.0f ) {
         mod_thirst( divide_roll_remainder( thirst_rate * rate_multiplier, 1.0 ) );

```


## base: b37e5a2:activity_item_handling.cpp

commit b37e5a239cd10f021458d4c73ecb934d8903d10f (2019-10-22): Add result for "no seed" farm zone type to avoid invalid recipe error (#34890)
file: src/activity_item_handling.cpp

### The change
```
diff --git a/src/activity_item_handling.cpp b/src/activity_item_handling.cpp
index 06d4cefd52..de6041d4dd 100644
--- a/src/activity_item_handling.cpp
+++ b/src/activity_item_handling.cpp
@@ -1462,60 +1462,65 @@ static activity_reason_info can_do_activity_there( const activity_id &act, playe
             if( !stuff_there.empty() ) {
                 return activity_reason_info::build( BLOCKING_TILE, false, static_cast<size_t>( index ) );
             }
             std::set<size_t> used_idx;
             const activity_reason_info act_info = find_base_construction( list_constructions, p, pre_inv,
                                                   src_loc, part_con_idx, static_cast<size_t>( index ), used_idx );
             return act_info;
         }
     } else if( act == activity_id( "ACT_MULTIPLE_FARM" ) ) {
         zones = mgr.get_zones( zone_type_id( "FARM_PLOT" ),
                                g->m.getabs( src_loc ) );
         for( const zone_data &zone : zones ) {
             if( g->m.has_flag_furn( "GROWTH_HARVEST", src_loc ) ) {
                 // simple work, pulling up plants, nothing else required.
                 return activity_reason_info::ok( NEEDS_HARVESTING );
             } else if( g->m.has_flag( "PLOWABLE", src_loc ) && !g->m.has_furn( src_loc ) ) {
                 if( p.has_quality( quality_id( "DIG" ), 1 ) ) {
                     // we have a shovel/hoe already, great
                     return activity_reason_info::ok( NEEDS_TILLING );
                 } else {
                     // we need a shovel/hoe
                     return activity_reason_info::fail( NEEDS_TILLING );
                 }
             } else if( g->m.has_flag_ter_or_furn( "PLANTABLE", src_loc ) && warm_enough_to_plant( src_loc ) ) {
                 if( g->m.has_items( src_loc ) ) {
                     return activity_reason_info::fail( BLOCKING_TILE );
                 } else {
                     // do we have the required seed on our person?
                     const auto options = dynamic_cast<const plot_options &>( zone.get_options() );
                     const std::string seed = options.get_seed();
+                    // If its a farm zone with no specified seed, and we've checked for tilling and harvesting.
+                    // then it means no further work can be done here
+                    if( seed == "No seed" ) {
+                        return activity_reason_info::fail( ALREADY_DONE );
+                    }
                     std::vector<item *> seed_inv = p.items_with( []( const item & itm ) {
                         return itm.is_seed();
                     } );
                     for( const auto elem : seed_inv ) {
                         if( elem->typeId() == itype_id( seed ) ) {
                             return activity_reason_info::ok( NEEDS_PLANTING );
                         }
                     }
                     // didnt find the seed, but maybe there are overlapping farm zones
                     // and another of the zones is for a seed that we have
                     // so loop again, and return false once all zones done.
                 }
 
             } else {
                 // cant plant, till or harvest
                 return activity_reason_info::fail( ALREADY_DONE );
             }
 
         }
         // looped through all zones, and only got here if its plantable, but have no seeds.
         return activity_reason_info::fail( NEEDS_PLANTING );
     } else if( act == activity_id( "ACT_FETCH_REQUIRED" ) ) {
         // we check if its possible to get all the requirements for fetching at two other places.
         // 1. before we even assign the fetch activity and;
         // 2. when we form the src_set to loop through at the beginning of the fetch activity.
         return activity_reason_info::ok( CAN_DO_FETCH );
     }
     // Shouldnt get here because the zones were checked previously. if it does, set enum reason as "no zone"
     return activity_reason_info::fail( NO_ZONE );
 }

```

### The later fix (0cdd80d196d9a0a408f17f999f2def40a08a5f36, 131 days later): Fix exception upon No Seed farming
```
0cdd80d196d9a0a408f17f999f2def40a08a5f36
2020-03-01
Fix exception upon No Seed farming



diff --git a/src/activity_item_handling.cpp b/src/activity_item_handling.cpp
index 38cf6f1271..f7dc4edef6 100644
--- a/src/activity_item_handling.cpp
+++ b/src/activity_item_handling.cpp
@@ -1521,11 +1521,11 @@ static activity_reason_info can_do_activity_there( const activity_id &act, playe
                     // do we have the required seed on our person?
                     const auto options = dynamic_cast<const plot_options &>( zone.get_options() );
                     const std::string seed = options.get_seed();
                     // If its a farm zone with no specified seed, and we've checked for tilling and harvesting.
                     // then it means no further work can be done here
-                    if( seed == "No seed" ) {
+                    if( seed.empty() ) {
                         return activity_reason_info::fail( ALREADY_DONE );
                     }
                     std::vector<item *> seed_inv = p.items_with( []( const item & itm ) {
                         return itm.is_seed();
                     } );

```


## base: 8a3d96d:output.cpp

commit 8a3d96dfa68c50ddb4db0c8c98f405adbeee4890 (2019-11-11): create item_info_data as parameter for draw_item_info (#35428)
file: src/output.cpp

### The change
```
diff --git a/src/output.cpp b/src/output.cpp
index 64d6061b35..47dca17830 100644
--- a/src/output.cpp
+++ b/src/output.cpp
@@ -613,79 +613,73 @@ int popup( const std::string &text, PopupFlags flags )
     if( flags & PF_NO_WAIT ) {
         pop.show();
         return UNKNOWN_UNICODE;
     } else {
         pop.context( "POPUP_WAIT" );
         const auto &res = pop.query();
         if( res.evt.type == CATA_INPUT_KEYBOARD ) {
             return res.evt.get_first_input();
         } else {
             return UNKNOWN_UNICODE;
         }
     }
 }
 
 void popup_status( const char *const title, const std::string &mes )
 {
     std::string text;
     if( !test_mode && title != nullptr ) {
         text += title;
         text += "\n";
     }
 
     popup( text + mes, PF_NO_WAIT );
 }
 
 //note that passing in iteminfo instances with sType == "DESCRIPTION" does special things
 //all this should probably be cleaned up at some point, rather than using a function for things it wasn't meant for
 // well frack, half the game uses it so: optional (int)selected argument causes entry highlight, and enter to return entry's key. Also it now returns int
 //@param without_getch don't wait getch, return = (int)' ';
 input_event draw_item_info( const int iLeft, const int iWidth, const int iTop, const int iHeight,
-                            const std::string &sItemName, const std::string &sTypeName,
-                            const std::vector<iteminfo> &vItemDisplay, const std::vector<iteminfo> &vItemCompare,
-                            int &selected, const bool without_getch, const bool without_border,
-                            const bool handle_scrolling, const bool scrollbar_left, const bool use_full_win,
-                            const unsigned int padding )
+                            item_info_data &data )
 {
     catacurses::window win =
         catacurses::newwin( iHeight, iWidth,
                             point( iLeft + VIEW_OFFSET_X, iTop + VIEW_OFFSET_Y ) );
 
 #if defined(TILES)
     clear_window_area( win );
 #endif // TILES
     wclear( win );
     wrefresh( win );
 
-    const auto result = draw_item_info(
-                            win, sItemName, sTypeName, vItemDisplay, vItemCompare, selected, without_getch,
-                            without_border, handle_scrolling, scrollbar_left, use_full_win, padding );
+    const input_event result = draw_item_info( win, data );
     return result;
 }
 
 std::string string_replace( std::string text, const std::string &before, const std::string &after )
 {
     // Check if there's something to replace (mandatory) and it's necessary (optional)
     // Second condition assumes that text is much longer than both &before and &after.
     if( before.empty() || before == after ) {
         return text;
     }
 
     const size_t before_len = before.length();
     const size_t after_len = after.length();
     size_t pos = 0;
 
     while( ( pos = text.find( before, pos ) ) != std::string::npos ) {
         text.replace( pos, before_len, after );
         pos += after_len;
     }
 
     return text;
 }
 
 std::string replace_colors( std::string text )
 {
     static const std::vector<std::pair<std::string, std::string>> info_colors = {
         {"info", get_all_colors().get_name( c_cyan )},
         {"stat", get_all_colors().get_name( c_light_blue )},
         {"header", get_all_colors().get_name( c_magenta )},
         {"bold", get_all_colors().get_name( c_white )},
@@ -792,129 +786,124 @@ std::string format_item_info( const std::vector<iteminfo> &vItemDisplay,
                                 if( i.bLowerIsBetter ) {
                                     thisColor = c_light_red;
                                 } else {
                                     thisColor = c_light_green;
                                 }
                             } else if( i.dValue < k.dValue ) {
                                 if( i.bLowerIsBetter ) {
                                     thisColor = c_light_green;
                                 } else {
                                     thisColor = c_light_red;
                                 }
                             }
                             break;
                         }
                     }
                 }
                 buffer += colorize( i.sValue, thisColor );
             }
             buffer += sPost;
 
             // Set bIsNewLine in case the next line should always start in a new line
             if( ( bIsNewLine = i.bNewLine ) ) {
                 buffer += "\n";
             }
         }
     }
 
     return buffer;
 }
 
-input_event draw_item_info( const catacurses::window &win, const std::string &sItemName,
-                            const std::string &sTypeName,
-                            const std::vector<iteminfo> &vItemDisplay,
-                            const std::vector<iteminfo> &vItemCompare,
-                            int &selected, const bool without_getch, const bool without_border,
-                            const bool handle_scrolling, const bool scrollbar_left, const bool use_full_win,
-                            const unsigned int padding )
+input_event draw_item_info( const catacurses::window &win, item_info_data &data )
 {
     std::string buffer;
-    int line_num = use_full_win || without_border ? 0 : 1;
-    if( !sItemName.empty() ) {
-        buffer += sItemName + "\n";
+    int line_num = data.use_full_win || data.without_border ? 0 : 1;
+    if( !data.get_item_name().empty() ) {
+        buffer += data.get_item_name() + "\n";
     }
-    if( sItemName != sTypeName && !sTypeName.empty() ) {
-        buffer += sTypeName + "\n";
+    if( data.get_item_name() != data.get_type_name() && !data.get_type_name().empty() ) {
+        buffer += data.get_type_name() + "\n";
     }
-    for( unsigned int i = 0; i < padding; i++ ) {
+    for( unsigned int i = 0; i < data.padding; i++ ) {
         buffer += "\n";
     }
 
-    buffer += format_item_info( vItemDisplay, vItemCompare );
+    buffer += format_item_info( data.get_item_display(), data.get_item_compare() );
 
-    const auto b = use_full_win ? 0 : ( without_border ? 1 : 2 );
-    const auto width = getmaxx( win ) - ( use_full_win ? 1 : b * 2 );
-    const auto height = getmaxy( win ) - ( use_full_win ? 0 : 2 );
+    const int b = data.use_full_win ? 0 : ( data.without_border ? 1 : 2 );
+    const int width = getmaxx( win ) - ( data.use_full_win ? 1 : b * 2 );
+    const int height = getmaxy( win ) - ( data.use_full_win ? 0 : 2 );
 
     input_event result;
     while( true ) {
         int iLines = 0;
         if( !buffer.empty() ) {
             const auto vFolded = foldstring( buffer, width - 1 );
             iLines = vFolded.size();
 
-            if( selected < 0 ) {
-                selected = 0;
+            if( data.selected < 0 ) {
+                data.selected = 0;
             } else if( iLines < height ) {
-                selected = 0;
-            } else if( selected >= iLines - height ) {
-                selected = iLines - height;
+                data.selected = 0;
+            } else if( data.selected >= iLines - height ) {
+                data.selected = iLines - height;
             }
 
-            fold_and_print_from( win, point( b, line_num ), width - 1, selected, c_light_gray, buffer );
+            fold_and_print_from( win, point( b, line_num ), width - 1, data.selected, c_light_gray, buffer );
 
-            draw_scrollbar( win, selected, height, iLines, point( scrollbar_left ? 0 : getmaxx( win ) - 1,
-                            ( without_border && use_full_win ? 0 : 1 ) ), BORDER_COLOR, true );
+            draw_scrollbar( win, data.selected, height, iLines,
+                            point( data.scrollbar_left ? 0 : getmaxx( win ) - 1,
+                                   ( data.without_border && data.use_full_win ? 0 : 1 ) ), BORDER_COLOR, true );
         }
 
-        if( !without_border ) {
+        if( !data.without_border ) {
             draw_custom_border( win, buffer.empty() );
             wrefresh( win );
         }
 
-        if( without_getch ) {
+        if( data.without_getch ) {
             break;
         }
 
         // TODO: use input context
         result = inp_mngr.get_input_event();
         const int ch = static_cast<int>( result.get_first_input() );
-        if( handle_scrolling && ch == KEY_PPAGE ) {
-            selected--;
+        if( data.handle_scrolling && ch == KEY_PPAGE ) {
+            data.selected--;
             werase( win );
-        } else if( handle_scrolling && ch == KEY_NPAGE ) {
-            selected++;
+        } else if( data.handle_scrolling && ch == KEY_NPAGE ) {
+            data.selected++;
             werase( win );
-        } else if( selected > 0 && ( ch == '\n' || ch == KEY_RIGHT ) ) {
+        } else if( data.selected > 0 && ( ch == '\n' || ch == KEY_RIGHT ) ) {
             result = input_event( static_cast<int>( '\n' ), CATA_INPUT_KEYBOARD );
             break;
-        } else if( selected == KEY_LEFT ) {
+        } else if( data.selected == KEY_LEFT ) {
             result = input_event( static_cast<int>( ' ' ), CATA_INPUT_KEYBOARD );
             break;
         } else {
             break;
         }
     }
 
     return result;
 }
 
 char rand_char()
 {
     switch( rng( 0, 9 ) ) {
         case 0:
             return '|';
         case 1:
             return '-';
         case 2:
             return '#';
         case 3:
             return '?';
         case 4:
             return '&';
         case 5:
             return '.';
         case 6:
             return '%';
         case 7:
             return '{';
         case 8:


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

input_event draw_item_info( const int iLeft, const int iWidth, const int iTop, const int iHeight,
                            item_info_data &data )
{
    catacurses::window win =
        catacurses::newwin( iHeight, iWidth,
                            point( iLeft + VIEW_OFFSET_X, iTop + VIEW_OFFSET_Y ) );

#if defined(TILES)
    clear_window_area( win );
#endif // TILES
    wclear( win );
    wrefresh( win );

    const input_event result = draw_item_info( win, data );
    return result;
}

input_event draw_item_info( const catacurses::window &win, item_info_data &data )
{
    std::string buffer;
    int line_num = data.use_full_win || data.without_border ? 0 : 1;
    if( !data.get_item_name().empty() ) {
        buffer += data.get_item_name() + "\n";
    }
    if( data.get_item_name() != data.get_type_name() && !data.get_type_name().empty() ) {
        buffer += data.get_type_name() + "\n";
    }
    for( unsigned int i = 0; i < data.padding; i++ ) {
        buffer += "\n";
    }

    buffer += format_item_info( data.get_item_display(), data.get_item_compare() );

    const int b = data.use_full_win ? 0 : ( data.without_border ? 1 : 2 );
    const int width = getmaxx( win ) - ( data.use_full_win ? 1 : b * 2 );
    const int height = getmaxy( win ) - ( data.use_full_win ? 0 : 2 );

    input_event result;
    while( true ) {
        int iLines = 0;
        if( !buffer.empty() ) {
            const auto vFolded = foldstring( buffer, width - 1 );
            iLines = vFolded.size();

            if( data.selected < 0 ) {
                data.selected = 0;
            } else if( iLines < height ) {
                data.selected = 0;
            } else if( data.selected >= iLines - height ) {
                data.selected = iLines - height;
            }

            fold_and_print_from( win, point( b, line_num ), width - 1, data.selected, c_light_gray, buffer );

            draw_scrollbar( win, data.selected, height, iLines,
                            point( data.scrollbar_left ? 0 : getmaxx( win ) - 1,
                                   ( data.without_border && data.use_full_win ? 0 : 1 ) ), BORDER_COLOR, true );
        }

        if( !data.without_border ) {
            draw_custom_border( win, buffer.empty() );
            wrefresh( win );
        }

        if( data.without_getch ) {
            break;
        }

        // TODO: use input context
        result = inp_mngr.get_input_event();
        const int ch = static_cast<int>( result.get_first_input() );
        if( data.handle_scrolling && ch == KEY_PPAGE ) {
            data.selected--;
            werase( win );
        } else if( data.handle_scrolling && ch == KEY_NPAGE ) {
            data.selected++;
            werase( win );
        } else if( data.selected > 0 && ( ch == '\n' || ch == KEY_RIGHT ) ) {
            result = input_event( static_cast<int>( '\n' ), CATA_INPUT_KEYBOARD );
            break;
        } else if( data.selected == KEY_LEFT ) {
            result = input_event( static_cast<int>( ' ' ), CATA_INPUT_KEYBOARD );
            break;
        } else {
            break;
        }
    }

    return result;
}

```

### The later fix (b1c187dea012fee2a7a90f45258eee48a503c0c7, 29 days later): Fix issue with scrolling in item description #35766 (#35929)
```
b1c187dea012fee2a7a90f45258eee48a503c0c7
2019-12-10
Fix issue with scrolling in item description #35766 (#35929)



diff --git a/src/output.cpp b/src/output.cpp
index f943f5fcc1..ef614fe5b3 100644
--- a/src/output.cpp
+++ b/src/output.cpp
@@ -838,21 +838,22 @@ input_event draw_item_info( const catacurses::window &win, item_info_data &data
         int iLines = 0;
         if( !buffer.empty() ) {
             const auto vFolded = foldstring( buffer, width - 1 );
             iLines = vFolded.size();
 
-            if( data.selected < 0 ) {
-                data.selected = 0;
+            if( *data.ptr_selected < 0 ) {
+                *data.ptr_selected = 0;
             } else if( iLines < height ) {
-                data.selected = 0;
-            } else if( data.selected >= iLines - height ) {
-                data.selected = iLines - height;
+                *data.ptr_selected = 0;
+            } else if( *data.ptr_selected >= iLines - height ) {
+                *data.ptr_selected = iLines - height;
             }
 
-            fold_and_print_from( win, point( b, line_num ), width - 1, data.selected, c_light_gray, buffer );
+            fold_and_print_from( win, point( b, line_num ), width - 1, *data.ptr_selected, c_light_gray,
+                                 buffer );
 
-            draw_scrollbar( win, data.selected, height, iLines,
+            draw_scrollbar( win, *data.ptr_selected, height, iLines,
                             point( data.scrollbar_left ? 0 : getmaxx( win ) - 1,
                                    ( data.without_border && data.use_full_win ? 0 : 1 ) ), BORDER_COLOR, true );
         }
 
         if( !data.without_border ) {
@@ -866,19 +867,19 @@ input_event draw_item_info( const catacurses::window &win, item_info_data &data
 
         // TODO: use input context
         result = inp_mngr.get_input_event();
         const int ch = static_cast<int>( result.get_first_input() );
         if( data.handle_scrolling && ch == KEY_PPAGE ) {
-            data.selected--;
+            ( *data.ptr_selected )--;
             werase( win );
         } else if( data.handle_scrolling && ch == KEY_NPAGE ) {
-            data.selected++;
+            ( *data.ptr_selected )++;
             werase( win );
-        } else if( data.selected > 0 && ( ch == '\n' || ch == KEY_RIGHT ) ) {
+        } else if( *data.ptr_selected > 0 && ( ch == '\n' || ch == KEY_RIGHT ) ) {
             result = input_event( static_cast<int>( '\n' ), CATA_INPUT_KEYBOARD );
             break;
-        } else if( data.selected == KEY_LEFT ) {
+        } else if( *data.ptr_selected == KEY_LEFT ) {
             result = input_event( static_cast<int>( ' ' ), CATA_INPUT_KEYBOARD );
             break;
         } else {
             break;
         }

```


## base: 19a0fb9:monster.cpp

commit 19a0fb983e8fce14280781f0bff0870697ee454e (2014-10-12): More traps!
file: src/monster.cpp

### The change
```
diff --git a/src/monster.cpp b/src/monster.cpp
index e3aca8e995..970c721acb 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -224,121 +224,122 @@ void monster::get_Attitude(nc_color &color, std::string &text) const
         case MATT_ATTACK:
             color = c_red;
             text = _("Hostile! ");
             break;
         case MATT_ZLAVE:
             color = c_green;
             text = _("Zombie slave ");
             break;
         default:
             color = h_red;
             text = "BUG: Behavior unnamed. (monster.cpp:get_Attitude)";
             break;
     }
 }
 
 int monster::print_info(WINDOW* w, int vStart, int vLines, int column) const
 {
     const int vEnd = vStart + vLines;
 
     mvwprintz(w, vStart++, column, c_white, "%s ", name().c_str());
     nc_color color = c_white;
     std::string attitude = "";
 
     get_Attitude(color, attitude);
     wprintz(w, color, "%s", attitude.c_str());
 
     if (has_effect("downed")) {
         wprintz(w, h_white, _("On ground"));
     } else if (has_effect("stunned")) {
         wprintz(w, h_white, _("Stunned"));
-    } else if (has_effect("beartrap")) {
+    } else if (has_effect("lightsnare") || has_effect("heavysnare") || has_effect("beartrap")) {
         wprintz(w, h_white, _("Trapped"));
     } else if (has_effect("tied")) {
         wprintz(w, h_white, _("Tied"));
     }
     std::string damage_info;
     nc_color col;
     if (hp >= type->hp) {
         damage_info = _("It is uninjured");
         col = c_green;
     } else if (hp >= type->hp * .8) {
         damage_info = _("It is lightly injured");
         col = c_ltgreen;
     } else if (hp >= type->hp * .6) {
         damage_info = _("It is moderately injured");
         col = c_yellow;
     } else if (hp >= type->hp * .3) {
         damage_info = _("It is heavily injured");
         col = c_yellow;
     } else if (hp >= type->hp * .1) {
         damage_info = _("It is severely injured");
         col = c_ltred;
     } else {
         damage_info = _("it is nearly dead");
         col = c_red;
     }
     mvwprintz(w, vStart++, column, col, "%s", damage_info.c_str());
 
     std::vector<std::string> lines = foldstring(type->description, getmaxx(w) - 1 - column);
     int numlines = lines.size();
     for (int i = 0; i < numlines && vStart <= vEnd; i++) {
         mvwprintz(w, vStart++, column, c_white, "%s", lines[i].c_str());
     }
 
     return vStart;
 }
 
 const std::string &monster::symbol() const
 {
     return type->sym;
 }
 
 nc_color monster::basic_symbol_color() const
 {
     return type->color;
 }
 
 nc_color monster::symbol_color() const
 {
     return color_with_effects();
 }
 
 bool monster::is_symbol_highlighted() const
 {
     return (friendly != 0);
 }
 
 nc_color monster::color_with_effects() const
 {
     nc_color ret = type->color;
-    if (has_effect("beartrap") || has_effect("stunned") || has_effect("downed") || has_effect("tied")) {
+    if (has_effect("beartrap") || has_effect("stunned") || has_effect("downed") || has_effect("tied") ||
+          has_effect("lightsnare") || has_effect("heavysnare")) {
         ret = hilite(ret);
     }
     if (has_effect("pacified")) {
         ret = invert_color(ret);
     }
     if (has_effect("onfire")) {
         ret = red_background(ret);
     }
     return ret;
 }
 
 bool monster::has_flag(const m_flag f) const
 {
  return type->has_flag(f);
 }
 
 bool monster::can_see() const
 {
  return has_flag(MF_SEES) && !has_effect("blind");
 }
 
 bool monster::can_hear() const
 {
  return has_flag(MF_HEARS) && !has_effect("deaf");
 }
 
 bool monster::can_submerge() const
 {
   return (has_flag(MF_NO_BREATHE) || has_flag(MF_SWIMS) || has_flag(MF_AQUATIC))
           && !has_flag(MF_ELECTRONIC);
@@ -882,106 +883,138 @@ void monster::deal_damage_handle_type(const damage_unit& du, body_part bp, int&
     case DT_CUT:
     case DT_STAB:
     case DT_HEAT:
     default:
         break;
     }
 
     Creature::deal_damage_handle_type(du, bp, damage, pain);
 }
 
 void monster::apply_damage(Creature* source, body_part /*bp*/, int dam) {
     if( dead ) {
         return;
     }
     hp -= dam;
     if( hp < 1 ) {
         die( source );
     } else if( dam > 0 ) {
         process_trigger( MTRIG_HURT, 1 + int( dam / 3 ) );
     }
 }
 
 void monster::die_in_explosion(Creature* source)
 {
     hp = -9999; // huge to trigger explosion and prevent corpse item
     die( source );
 }
 
 bool monster::move_effects()
 {
-    if (has_effect("beartrap") || has_effect("tied")) {
+    if (has_effect("tied")) {
         return false;
     }
     if (has_effect("downed")) {
+        remove_effect("downed");
+        add_msg(_("The %s climbs to it's feet!"), name().c_str());
+        return false;
+    }
+    if (has_effect("lightsnare")) {
+        if(x_in_y(type->melee_dice * type->melee_sides, 12)) {
+            remove_effect("lightsnare");
+            g->m.spawn_item(xpos(), ypos(), "string_36");
+            g->m.spawn_item(xpos(), ypos(), "snare_trigger");
+            add_msg(_("The %s escapes the light snare!"), name().c_str());
+        }
+        return false;
+    }
+    if (has_effect("heavysnare")) {
+        if (type->melee_dice * type->melee_sides >= 7) {
+            if(x_in_y(type->melee_dice * type->melee_sides, 32)) {
+                remove_effect("lightsnare");
+                g->m.spawn_item(xpos(), ypos(), "rope_6");
+                g->m.spawn_item(xpos(), ypos(), "snare_trigger");
+                add_msg(_("The %s escapes the heavy snare!"), name().c_str());
+            }
+        }
+        return false;
+    }
+    if (has_effect("beartrap")) {
+        if (type->melee_dice * type->melee_sides >= 18) {
+            if(x_in_y(type->melee_dice * type->melee_sides, 200)) {
+                remove_effect("lightsnare");
+                g->m.spawn_item(xpos(), ypos(), "beartrap");
+                add_msg(_("The %s escapes the bear trap!"), name().c_str());
+            }
+        }
         return false;
     }
     return Creature::move_effects();
 }
 
 void monster::add_effect(efftype_id eff_id, int dur, body_part bp, bool permanent, int intensity)
 {
     bp = num_bp;
     Creature::add_effect(eff_id, dur, bp, permanent, intensity);
 }
 
 int monster::get_armor_cut(body_part bp) const
 {
     (void) bp;
     // TODO: Add support for worn armor?
     return int(type->armor_cut) + armor_bash_bonus;
 }
 
 int monster::get_armor_bash(body_part bp) const
 {
     (void) bp;
     return int(type->armor_bash) + armor_cut_bonus;
 }
 
 int monster::hit_roll() const {
     //Unstable ground chance of failure
     if (has_effect("bouldering")) {
         if(one_in(type->melee_skill)) {
             return 0;
         }
     }
     
     return dice(type->melee_skill, 10);
 }
 
 int monster::get_dodge() const
 {
     if (has_effect("downed")) {
         return 0;
     }
     int ret = type->sk_dodge;
-    if (has_effect("beartrap") || has_effect("tied")) {
+    if (has_effect("lightsnare") || has_effect("heavysnare") || has_effect("beartrap") || has_effect("tied")) {
         ret /= 2;
     }
     if (moves <= 0 - 100 - get_speed()) {
         ret = rng(0, ret);
     }
     return ret + get_dodge_bonus();
 }
 
 int monster::get_melee() const
 {
     return type->melee_skill;
 }
 
 int monster::dodge_roll()
 {
     if (has_effect("bouldering")) {
         if(one_in(type->sk_dodge)) {
             return 0;
         }
     }
 
     int numdice = get_dodge();
 
     switch (type->size) {
         case MS_TINY:
             numdice += 6;
             break;
         case MS_SMALL:
             numdice += 3;
             break;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return name_with_armor();
}

void monster::get_HP_Bar(nc_color &color, std::string &text) const
{
    ::get_HP_Bar(hp, type->hp, color, text, true);
}

void monster::get_Attitude(nc_color &color, std::string &text) const
{
    switch (attitude(&(g->u))) {
        case MATT_FRIEND:
            color = h_white;
            text = _("Friendly ");
            break;
        case MATT_FPASSIVE:
            color = h_white;
            text = _("Passive ");
            break;
        case MATT_FLEE:
            color = c_green;
            text = _("Fleeing! ");
            break;
        case MATT_IGNORE:
            color = c_ltgray;
            text = _("Ignoring ");
            break;
        case MATT_FOLLOW:
            color = c_yellow;
            text = _("Tracking ");
            break;
        case MATT_ATTACK:
            color = c_red;
            text = _("Hostile! ");
            break;
        case MATT_ZLAVE:
            color = c_green;
            text = _("Zombie slave ");
            break;
        default:
            color = h_red;
            text = "BUG: Behavior unnamed. (monster.cpp:get_Attitude)";
            break;
    }

    return color_with_effects();
}

bool monster::is_symbol_highlighted() const
{
    return (friendly != 0);
}

nc_color monster::color_with_effects() const
{
    nc_color ret = type->color;
    if (has_effect("beartrap") || has_effect("stunned") || has_effect("downed") || has_effect("tied") ||
          has_effect("lightsnare") || has_effect("heavysnare")) {
        ret = hilite(ret);
    }

    return dice(type->melee_skill, 10);
}

int monster::get_dodge() const
{
    if (has_effect("downed")) {
        return 0;
    }

```

### The later fix (c49bb77fb5eb8a68f9e61cfcb328f89ff95a55a0, 60 days later): Fix removal of wrong effect.
```
c49bb77fb5eb8a68f9e61cfcb328f89ff95a55a0
2014-12-11
Fix removal of wrong effect.



diff --git a/src/monster.cpp b/src/monster.cpp
index 28d50ef61f..fc750a99c7 100644
--- a/src/monster.cpp
+++ b/src/monster.cpp
@@ -973,11 +973,11 @@ bool monster::move_effects()
         return false;
     }
     if (has_effect("heavysnare")) {
         if (type->melee_dice * type->melee_sides >= 7) {
             if(x_in_y(type->melee_dice * type->melee_sides, 32)) {
-                remove_effect("lightsnare");
+                remove_effect("heavysnare");
                 g->m.spawn_item(xpos(), ypos(), "rope_6");
                 g->m.spawn_item(xpos(), ypos(), "snare_trigger");
                 if (u_see_me) {
                     add_msg(_("The %s escapes the heavy snare!"), name().c_str());
                 }
@@ -986,11 +986,11 @@ bool monster::move_effects()
         return false;
     }
     if (has_effect("beartrap")) {
         if (type->melee_dice * type->melee_sides >= 18) {
             if(x_in_y(type->melee_dice * type->melee_sides, 200)) {
-                remove_effect("lightsnare");
+                remove_effect("beartrap");
                 g->m.spawn_item(xpos(), ypos(), "beartrap");
                 if (u_see_me) {
                     add_msg(_("The %s escapes the bear trap!"), name().c_str());
                 }
             }

```


## base: 0be98e2:game.cpp

commit 0be98e21eaf1ee7191ffdaba9f13118421c815ac (2015-12-13): consolidate duplicate entries on the kill count screen and memorial entries
file: src/game.cpp

### The change
```
diff --git a/src/game.cpp b/src/game.cpp
index 9ff94d9cda..eb255b3db5 100644
--- a/src/game.cpp
+++ b/src/game.cpp
@@ -4392,73 +4392,86 @@ void game::debug()
         for( const auto &elem : u.mutation_category_level ) {
             add_msg("%s: %d", elem.first.c_str(), elem.second);
         }
     }
     break;
     case 29:
     {
         overmap::draw_editor();
     }
     break;
     }
     erase();
     refresh_all();
 }
 
 void game::draw_overmap()
 {
     overmap::draw_overmap();
     refresh_all();
 }
 
 void game::disp_kills()
 {
     WINDOW *w = newwin(FULL_SCREEN_HEIGHT, FULL_SCREEN_WIDTH,
                        std::max(0, (TERMY - FULL_SCREEN_HEIGHT) / 2),
                        std::max(0, (TERMX - FULL_SCREEN_WIDTH) / 2));
 
     std::vector<std::string> data;
     int totalkills = 0;
     const int colum_width = (getmaxx(w) - 2) / 3; // minus border
+
+    std::unordered_map<std::tuple<std::string,std::string,std::string,std::string>,int> kill_counts;
+
+    // map <sym, name, plural name, color> to kill count
     for( auto &elem : kills ) {
         const mtype &m = elem.first.obj();
+        kill_counts[std::tuple<std::string,std::string,std::string,std::string>(
+            m.sym,
+            m.nname(),
+            m.nname( elem.second ),
+            string_from_color(m.color)
+        )] += elem.second;
+        totalkills += elem.second;
+    }
+
+    for (const auto entry : kill_counts) {
         std::ostringstream buffer;
-        buffer << "<color_" << string_from_color(m.color) << ">";
-        buffer << m.sym << " " << m.nname();
+        buffer << "<color_" << std::get<3>(entry.first) << ">";
+        buffer << std::get<0>(entry.first) << " " << std::get<2>(entry.first);
         buffer << "</color>";
-        const int w = colum_width - utf8_width(m.nname());
+        const int w = colum_width - utf8_width(std::get<2>(entry.first));
         buffer.width(w - 3); // gap between cols, monster sym, space
         buffer.fill(' ');
-        buffer << elem.second;
+        buffer << entry.second;
         buffer.width(0);
         data.push_back(buffer.str());
-        totalkills += elem.second;
     }
     std::ostringstream buffer;
     if (data.empty()) {
         buffer << _("You haven't killed any monsters yet!");
     } else {
         buffer << string_format(_("KILL COUNT: %d"), totalkills);
     }
     display_table(w, buffer.str(), 3, data);
 
     werase(w);
     wrefresh(w);
     delwin(w);
     refresh_all();
 }
 
 void game::disp_NPC_epilogues()
 {
     WINDOW *w = newwin(FULL_SCREEN_HEIGHT, FULL_SCREEN_WIDTH,
                        std::max(0, (TERMY - FULL_SCREEN_HEIGHT) / 2),
                        std::max(0, (TERMX - FULL_SCREEN_WIDTH) / 2));
     std::vector<std::string> data;
     epilogue epi;
     //This search needs to be expanded to all NPCs
     for( auto &elem : active_npc ) {
         if(elem->is_friend()) {
             if (elem->male){
                 epi.random_by_group("male", elem->name);
             } else {
                 epi.random_by_group("female", elem->name);
             }

```

### The later fix (14925f663b39d834e00d0b2051957e4f6eaf8e1d, 2 days later): Styling and remove pluralization handling that made monster kill count merging incorrect.
```
14925f663b39d834e00d0b2051957e4f6eaf8e1d
2015-12-15
Styling and remove pluralization handling that made monster kill count merging incorrect.



diff --git a/src/game.cpp b/src/game.cpp
index 714f8c910f..88c8fc61cf 100644
--- a/src/game.cpp
+++ b/src/game.cpp
@@ -4425,47 +4425,46 @@ void game::disp_kills()
 
     std::vector<std::string> data;
     int totalkills = 0;
     const int colum_width = (getmaxx(w) - 2) / 3; // minus border
 
-    std::unordered_map<std::tuple<std::string,std::string,std::string,std::string>,int> kill_counts;
+    std::map<std::tuple<std::string,std::string,std::string>,int> kill_counts;
 
-    // map <sym, name, plural name, color> to kill count
+    // map <name, sym, color> to kill count
     for( auto &elem : kills ) {
         const mtype &m = elem.first.obj();
-        kill_counts[std::tuple<std::string,std::string,std::string,std::string>(
-            m.sym,
+        kill_counts[std::tuple<std::string,std::string,std::string>(
             m.nname(),
-            m.nname( elem.second ),
-            string_from_color(m.color)
+            m.sym,
+            string_from_color( m.color )
         )] += elem.second;
         totalkills += elem.second;
     }
 
-    for (const auto entry : kill_counts) {
+    for( const auto &entry : kill_counts ) {
         std::ostringstream buffer;
-        buffer << "<color_" << std::get<3>(entry.first) << ">";
-        buffer << std::get<0>(entry.first) << " " << std::get<2>(entry.first);
+        buffer << "<color_" << std::get<2>( entry.first ) << ">";
+        buffer << std::get<1>( entry.first ) << " " << std::get<0>( entry.first );
         buffer << "</color>";
-        const int w = colum_width - utf8_width(std::get<2>(entry.first));
-        buffer.width(w - 3); // gap between cols, monster sym, space
+        const int w = colum_width - utf8_width( std::get<0>( entry.first ) );
+        buffer.width( w - 3 ); // gap between cols, monster sym, space
         buffer.fill(' ');
         buffer << entry.second;
-        buffer.width(0);
-        data.push_back(buffer.str());
+        buffer.width( 0 );
+        data.push_back( buffer.str() );
     }
     std::ostringstream buffer;
-    if (data.empty()) {
-        buffer << _("You haven't killed any monsters yet!");
+    if( data.empty() ) {
+        buffer << _( "You haven't killed any monsters yet!" );
     } else {
-        buffer << string_format(_("KILL COUNT: %d"), totalkills);
+        buffer << string_format( _( "KILL COUNT: %d" ), totalkills );
     }
-    display_table(w, buffer.str(), 3, data);
+    display_table( w, buffer.str(), 3, data );
 
-    werase(w);
-    wrefresh(w);
-    delwin(w);
+    werase( w );
+    wrefresh( w );
+    delwin( w );
     refresh_all();
 }
 
 void game::disp_NPC_epilogues()
 {

```


## base: f2d7e35:game.cpp

commit f2d7e35e341266048c2eea9a603927f2988d452a (2012-07-07): fix the dynamic lighting
file: game.cpp

### The change
```
diff --git a/game.cpp b/game.cpp
index c898c4ff97..7a0783fe9e 100644
--- a/game.cpp
+++ b/game.cpp
@@ -3338,61 +3338,61 @@ void game::explosion(int x, int y, int power, int shrapnel, bool fire)
   mvwputch(w_terrain, y - i + SEEY - u.posy, x + i + SEEX - u.posx, c_red,'\\');
   mvwputch(w_terrain, y + i + SEEY - u.posy, x - i + SEEX - u.posx, c_red,'\\');
   mvwputch(w_terrain, y + i + SEEY - u.posy, x + i + SEEX - u.posx, c_red, '/');
   for (int j = 1 - i; j < 0 + i; j++) {
    mvwputch(w_terrain, y - i + SEEY - u.posy, x + j + SEEX - u.posx, c_red,'-');
    mvwputch(w_terrain, y + i + SEEY - u.posy, x + j + SEEX - u.posx, c_red,'-');
    mvwputch(w_terrain, y + j + SEEY - u.posy, x - i + SEEX - u.posx, c_red,'|');
    mvwputch(w_terrain, y + j + SEEY - u.posy, x + i + SEEX - u.posx, c_red,'|');
   }
   wrefresh(w_terrain);
   nanosleep(&ts, NULL);
  }
 
 // The rest of the function is shrapnel
  if (shrapnel <= 0)
   return;
  int sx, sy, t, ijunk, tx, ty;
  std::vector<point> traj;
  ts.tv_sec = 0;
  ts.tv_nsec = BULLET_SPEED;	// Reset for animation of bullets
  for (int i = 0; i < shrapnel; i++) {
   sx = rng(x - 2 * radius, x + 2 * radius);
   sy = rng(y - 2 * radius, y + 2 * radius);
   if (m.sees(x, y, sx, sy, 50, t))
    traj = line_to(x, y, sx, sy, t);
   else
    traj = line_to(x, y, sx, sy, 0);
   dam = rng(20, 60);
   for (int j = 0; j < traj.size(); j++) {
    if (j > 0 && u_see(traj[j - 1].x, traj[j - 1].y, ijunk))
-    m.drawsq(w_terrain, u, traj[j - 1].x, traj[j - 1].y, false, true);
+    m.drawsq(w_terrain, u, traj[j - 1].x, traj[j - 1].y, false, true, false);
    if (u_see(traj[j].x, traj[j].y, ijunk)) {
     mvwputch(w_terrain, traj[j].y + SEEY - u.posy,
                         traj[j].x + SEEX - u.posx, c_red, '`');
     wrefresh(w_terrain);
     nanosleep(&ts, NULL);
    }
    tx = traj[j].x;
    ty = traj[j].y;
    if (mon_at(tx, ty) != -1) {
     dam -= z[mon_at(tx, ty)].armor_cut();
     if (z[mon_at(tx, ty)].hurt(dam))
      kill_mon(mon_at(tx, ty));
    } else if (npc_at(tx, ty) != -1) {
     body_part hit = random_body_part();
     if (hit == bp_eyes || hit == bp_mouth || hit == bp_head)
      dam = rng(2 * dam, 5 * dam);
     else if (hit == bp_torso)
      dam = rng(1.5 * dam, 3 * dam);
     int npcdex = npc_at(tx, ty);
     active_npc[npcdex].hit(this, hit, rng(0, 1), 0, dam);
     if (active_npc[npcdex].hp_cur[hp_head] <= 0 ||
         active_npc[npcdex].hp_cur[hp_torso] <= 0) {
      active_npc[npcdex].die(this);
      active_npc.erase(active_npc.begin() + npcdex);
     }
    } else if (tx == u.posx && ty == u.posy) {
     body_part hit = random_body_part();
     int side = rng(0, 1);
     add_msg("Shrapnel hits your %s!", body_part_name(hit, side).c_str());
     u.hit(this, hit, rng(0, 1), 0, dam);
@@ -4396,77 +4396,77 @@ point game::look_around()
     mvwprintw(w_look, 1, 1, "%s; Movement cost %d", m.tername(lx, ly).c_str(),
                                                     m.move_cost(lx, ly) * 50);
    mvwprintw(w_look, 2, 1, "%s", m.features(lx, ly).c_str());
    field tmpfield = m.field_at(lx, ly);
    if (tmpfield.type != fd_null)
     mvwprintz(w_look, 4, 1, fieldlist[tmpfield.type].color[tmpfield.density-1],
               "%s", fieldlist[tmpfield.type].name[tmpfield.density-1].c_str());
    if (m.tr_at(lx, ly) != tr_null &&
        u.per_cur - u.encumb(bp_eyes) >= traps[m.tr_at(lx, ly)]->visibility)
     mvwprintz(w_look, 5, 1, traps[m.tr_at(lx, ly)]->color, "%s",
               traps[m.tr_at(lx, ly)]->name.c_str());
 
    int dex = mon_at(lx, ly);
    if (dex != -1 && u_see(&(z[dex]), junk)) {
     z[mon_at(lx, ly)].draw(w_terrain, u.posx, u.posy, true);
     z[mon_at(lx, ly)].print_info(this, w_look);
     if (m.i_at(lx, ly).size() > 1)
      mvwprintw(w_look, 3, 1, "There are several items there.");
     else if (m.i_at(lx, ly).size() == 1)
      mvwprintw(w_look, 3, 1, "There is an item there.");
    } else if (npc_at(lx, ly) != -1) {
     active_npc[npc_at(lx, ly)].draw(w_terrain, u.posx, u.posy, true);
     active_npc[npc_at(lx, ly)].print_info(w_look);
     if (m.i_at(lx, ly).size() > 1)
      mvwprintw(w_look, 3, 1, "There are several items there.");
     else if (m.i_at(lx, ly).size() == 1)
      mvwprintw(w_look, 3, 1, "There is an item there.");
    } else if (veh) {
      mvwprintw(w_look, 3, 1, "There is a %s there. Parts:", veh->name.c_str());
      veh->print_part_desc(w_look, 4, 48, veh_part);
-     m.drawsq(w_terrain, u, lx, ly, true, true);
+     m.drawsq(w_terrain, u, lx, ly, true, true, false
    } else if (m.i_at(lx, ly).size() > 0) {
     mvwprintw(w_look, 3, 1, "There is a %s there.",
               m.i_at(lx, ly)[0].tname(this).c_str());
     if (m.i_at(lx, ly).size() > 1)
      mvwprintw(w_look, 4, 1, "There are other items there as well.");
-    m.drawsq(w_terrain, u, lx, ly, true, true);
+    m.drawsq(w_terrain, u, lx, ly, true, true, false);
    } else
-    m.drawsq(w_terrain, u, lx, ly, true, true);
+    m.drawsq(w_terrain, u, lx, ly, true, true, false);
 
   } else if (lx == u.posx && ly == u.posy) {
    mvwputch_inv(w_terrain, SEEX, SEEY, u.color(), '@');
    mvwprintw(w_look, 1, 1, "You (%s)", u.name.c_str());
    if (veh) {
     mvwprintw(w_look, 3, 1, "There is a %s there. Parts:", veh->name.c_str());
     veh->print_part_desc(w_look, 4, 48, veh_part);
-    m.drawsq(w_terrain, u, lx, ly, true, true);
+    m.drawsq(w_terrain, u, lx, ly, true, true, false);
    }
 
   } else {
    mvwputch(w_terrain, ly - u.posy + SEEY, lx - u.posx + SEEX, c_white, 'x');
    mvwprintw(w_look, 1, 1, "Unseen.");
   }
   wrefresh(w_look);
   wrefresh(w_terrain);
  } while (ch != ' ' && ch != KEY_ESCAPE && ch != '\n');
  if (ch == '\n')
   return point(lx, ly);
  return point(-1, -1);
 }
 
 // Pick up items at (posx, posy).
 void game::pickup(int posx, int posy, int min)
 {
  write_msg();
  if (u.weapon.type->id == itm_bio_claws) {
   add_msg("You cannot pick up items with your claws out!");
   return;
  }
  bool weight_is_okay = (u.weight_carried() <= u.weight_capacity() * .25);
  bool volume_is_okay = (u.volume_carried() <= u.volume_capacity() -  2);
  bool from_veh = false;
  int veh_part = 0;
  vehicle *veh = m.veh_at (posx, posy, veh_part);
  if (veh) {
   veh_part = veh->part_with_feature(veh_part, vpf_cargo, false);
   from_veh = veh && veh_part >= 0 &&
@@ -5070,61 +5070,61 @@ void game::plthrow()
 {
  char ch = inv("Throw item:");
  int range = u.throw_range(u.lookup_item(ch));
  if (range < 0) {
   add_msg("You don't have that item.");
   return;
  } else if (range == 0) {
   add_msg("That is too heavy to throw.");
   return;
  }
  item thrown = u.i_at(ch);
  if (thrown.type->id > num_items && thrown.type->id < num_all_items) {
   add_msg("That's part of your body, you can't throw that!");
   return;
  }
 
  int sight_range = u.sight_range(light_level());
  if (range < sight_range)
   range = sight_range;
  int x = u.posx, y = u.posy;
  int x0 = x - range;
  int y0 = y - range;
  int x1 = x + range;
  int y1 = y + range;
  int junk;
 
  for (int j = u.posx - SEEX; j <= u.posx + SEEX; j++) {
   for (int k = u.posy - SEEY; k <= u.posy + SEEY; k++) {
    if (u_see(j, k, junk)) {
     if (k >= y0 && k <= y1 && j >= x0 && j <= x1)
-     m.drawsq(w_terrain, u, j, k, false, true);
+     m.drawsq(w_terrain, u, j, k, false, true, false);
     else
      mvwputch(w_terrain, k + SEEY - u.posy, j + SEEX - u.posx, c_dkgray, '#');
    }
   }
  }
 
  std::vector <monster> mon_targets;
  std::vector <int> targetindices;
  int passtarget = -1;
  for (int i = 0; i < z.size(); i++) {
   if (u_see(&(z[i]), junk) && z[i].posx >= x0 && z[i].posx <= x1 &&
                               z[i].posy >= y0 && z[i].posy <= y1) {
    mon_targets.push_back(z[i]);
    targetindices.push_back(i);
    if (i == last_target)
     passtarget = mon_targets.size() - 1;
    z[i].draw(w_terrain, u.posx, u.posy, true);
   }
  }
 
  // target() sets x and y, or returns false if we canceled (by pressing Esc)
  std::vector <point> trajectory = target(x, y, x0, y0, x1, y1, mon_targets,
                                          passtarget, &thrown);
  if (trajectory.size() == 0)
   return;
  if (passtarget != -1)
   last_target = targetindices[passtarget];
 
  u.i_rem(ch);
  u.moves -= 125;
@@ -5153,61 +5153,61 @@ void game::plfire(bool burst)
   refresh_all();
  }
  if (u.weapon.charges == 0) {
   add_msg("You need to reload!");
   return;
  }
  if (u.weapon.has_flag(IF_FIRE_100) && u.weapon.charges < 100) {
   add_msg("Your %s needs 100 charges to fire!", u.weapon.tname().c_str());
   return;
  }
  if (u.weapon.has_flag(IF_USE_UPS) && !u.has_charges(itm_UPS_off, 5) &&
      !u.has_charges(itm_UPS_on, 5)) {
   add_msg("You need a UPS with at least 5 charges to fire that!");
   return;
  }
 
  int junk;
  int range = u.weapon.range(&u);
  int sight_range = u.sight_range(light_level());
  if (range > sight_range)
   range = sight_range;
  int x = u.posx, y = u.posy;
  int x0 = x - range;
  int y0 = y - range;
  int x1 = x + range;
  int y1 = y + range;
  for (int j = x - SEEX; j <= x + SEEX; j++) {
   for (int k = y - SEEY; k <= y + SEEY; k++) {
    if (u_see(j, k, junk)) {
     if (k >= y0 && k <= y1 && j >= x0 && j <= x1)
-     m.drawsq(w_terrain, u, j, k, false, true);
+     m.drawsq(w_terrain, u, j, k, false, true, false);
     else
      mvwputch(w_terrain, k + SEEY - y, j + SEEX - x, c_dkgray, '#');
    }
   }
  }
 // Populate a list of targets with the zombies in range and visible
  std::vector <monster> mon_targets;
  std::vector <int> targetindices;
  int passtarget = -1;
  for (int i = 0; i < z.size(); i++) {
   if (z[i].posx >= x0 && z[i].posx <= x1 &&
       z[i].posy >= y0 && z[i].posy <= y1 &&
       z[i].friendly == 0 && u_see(&(z[i]), junk)) {
    mon_targets.push_back(z[i]);
    targetindices.push_back(i);
    if (i == last_target)
     passtarget = mon_targets.size() - 1;
    z[i].draw(w_terrain, u.posx, u.posy, true);
   }
  }
 
  // target() sets x and y, and returns an empty vector if we canceled (Esc)
  std::vector <point> trajectory = target(x, y, x0, y0, x1, y1, mon_targets,
                                          passtarget, &u.weapon);
  if (trajectory.size() == 0)
   return;
  if (passtarget != -1) { // We picked a real live target
   last_target = targetindices[passtarget]; // Make it our default for next time
   z[targetindices[passtarget]].add_effect(ME_HIT_BY_PLAYER, 100);
  }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    else if (m.i_at(lx, ly).size() == 1)
     mvwprintw(w_look, 3, 1, "There is an item there.");
   } else if (veh) {
     mvwprintw(w_look, 3, 1, "There is a %s there. Parts:", veh->name.c_str());
     veh->print_part_desc(w_look, 4, 48, veh_part);
     m.drawsq(w_terrain, u, lx, ly, true, true, false
   } else if (m.i_at(lx, ly).size() > 0) {
    mvwprintw(w_look, 3, 1, "There is a %s there.",
              m.i_at(lx, ly)[0].tname(this).c_str());
    if (m.i_at(lx, ly).size() > 1)
     mvwprintw(w_look, 4, 1, "There are other items there as well.");
    m.drawsq(w_terrain, u, lx, ly, true, true, false);
   } else
    m.drawsq(w_terrain, u, lx, ly, true, true, false);

  } else if (lx == u.posx && ly == u.posy) {
   mvwputch_inv(w_terrain, SEEX, SEEY, u.color(), '@');
   mvwprintw(w_look, 1, 1, "You (%s)", u.name.c_str());
   if (veh) {
    mvwprintw(w_look, 3, 1, "There is a %s there. Parts:", veh->name.c_str());
    veh->print_part_desc(w_look, 4, 48, veh_part);
    m.drawsq(w_terrain, u, lx, ly, true, true, false);
   }

  } else {
   mvwputch(w_terrain, ly - u.posy + SEEY, lx - u.posx + SEEX, c_white, 'x');
   mvwprintw(w_look, 1, 1, "Unseen.");
  }
  wrefresh(w_look);
  wrefresh(w_terrain);
 } while (ch != ' ' && ch != KEY_ESCAPE && ch != '\n');
 if (ch == '\n')
  return point(lx, ly);
 return point(-1, -1);
}

// Pick up items at (posx, posy).
void game::pickup(int posx, int posy, int min)
{
 write_msg();
 if (u.weapon.type->id == itm_bio_claws) {
  add_msg("You cannot pick up items with your claws out!");
  return;
 }
 bool weight_is_okay = (u.weight_carried() <= u.weight_capacity() * .25);
 bool volume_is_okay = (u.volume_carried() <= u.volume_capacity() -  2);
 bool from_veh = false;
 int veh_part = 0;
 vehicle *veh = m.veh_at (posx, posy, veh_part);
 if (veh) {
  veh_part = veh->part_with_feature(veh_part, vpf_cargo, false);
  from_veh = veh && veh_part >= 0 &&
             veh->parts[veh_part].items.size() > 0 &&
             query_yn("Get items from %s?", veh->part_info(veh_part).name);
 }
// Picking up water?
 if ((!from_veh) && m.i_at(posx, posy).size() == 0) {
  if (m.has_flag(swimmable, posx, posy) || m.ter(posx, posy) == t_toilet) {
   item water = m.water_from(posx, posy);
   if (query_yn("Drink from your hands?")) {
    u.inv.push_back(water);
    u.eat(this, u.inv.size() - 1);
    u.moves -= 350;
   } else {
    handle_liquid(water, true, false);
    u.moves -= 100;
   }
  }
  return;
// Few item here, just get it
 } else if ((from_veh ? veh->parts[veh_part].items.size() :
                        m.i_at(posx, posy).size()          ) <= min) {
  int iter = 0;
  item newit = from_veh ? veh->parts[veh_part].items[0] : m.i_at(posx, posy)[0];
  if (newit.made_of(LIQUID)) {
   add_msg("You can't pick up a liquid!");
   return;
  }
  if (newit.invlet == 0) {
   newit.invlet = nextinv;
   advance_nextinv();
  }
  while (iter < 52 && u.has_item(newit.invlet) &&
         !u.i_at(newit.invlet).stacks_with(newit)) {
   newit.invlet = nextinv;
   iter++;
   advance_nextinv();
  }
  if (iter == 52) {
   add_msg("You're carrying too many items!");
   return;
  } else if (u.weight_carried() + newit.weight() > u.weight_capacity()) {
   add_msg("The %s is too heavy!", newit.tname(this).c_str());
   decrease_nextinv();
  } else if (u.volume_carried() + newit.volume() > u.volume_capacity()) {
   if (u.is_armed()) {
    if (!u.weapon.has_flag(IF_NO_UNWIELD)) {
     if (newit.is_armor() && // Armor can be instantly worn
         query_yn("Put on the %s?", newit.tname(this).c_str()))
      u.wear_item(this, &newit);
     else if (query_yn("Drop your %s and pick up %s?",
               u.weapon.tname(this).c_str(), newit.tname(this).c_str())) {
      if (from_veh)
       veh->remove_item (veh_part, 0);
      else
       m.i_clear(posx, posy);
      m.add_item(posx, posy, u.remove_weapon());
      u.i_add(newit);
      u.wield(this, u.inv.size() - 1);
      u.moves -= 100;
      add_msg("Wielding %c - %s", newit.invlet, newit.tname(this).c_str());
     } else
      decrease_nextinv();
    } else {
     add_msg("There's no room in your inventory for the %s, and you can't\
 unwield your %s.", newit.tname(this).c_str(), u.weapon.tname(this).c_str());
     decrease_nextinv();
    }

```

### The later fix (46972840c0a4c272b78df2c0487bdf0774f03e8f, 6 days later): fix mistake made in merge
```
46972840c0a4c272b78df2c0487bdf0774f03e8f
2012-07-13
fix mistake made in merge



diff --git a/game.cpp b/game.cpp
index 6e12c42fa7..fb1a89a602 100644
--- a/game.cpp
+++ b/game.cpp
@@ -4458,11 +4458,11 @@ point game::look_around()
     else if (m.i_at(lx, ly).size() == 1)
      mvwprintw(w_look, 3, 1, "There is an item there.");
    } else if (veh) {
      mvwprintw(w_look, 3, 1, "There is a %s there. Parts:", veh->name.c_str());
      veh->print_part_desc(w_look, 4, 48, veh_part);
-     m.drawsq(w_terrain, u, lx, ly, true, true, false
+     m.drawsq(w_terrain, u, lx, ly, true, true, false);
    } else if (m.i_at(lx, ly).size() > 0) {
     mvwprintw(w_look, 3, 1, "There is a %s there.",
               m.i_at(lx, ly)[0].tname(this).c_str());
     if (m.i_at(lx, ly).size() > 1)
      mvwprintw(w_look, 4, 1, "There are other items there as well.");

```


## base: 98c812a:mtypedef.cpp

commit 98c812aae8001d774774ab70dc709579e06657ef (2013-07-04): Added basic sludge crawler monster
file: mtypedef.cpp

### The change
```
diff --git a/mtypedef.cpp b/mtypedef.cpp
index f5e01ea85b..15091ebaa9 100644
--- a/mtypedef.cpp
+++ b/mtypedef.cpp
@@ -243,60 +243,73 @@ ANGER(MTRIG_HURT, MTRIG_FRIEND_DIED, MTRIG_PLAYER_CLOSE, MTRIG_SOUND);
 mon("graboid",	species_worm, 'S',	c_red,		MS_HUGE,	"flesh",
 //	dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
 	 17, 30,120,180, 11,  3,  8,  4,  0,  5,  5,  0,180,  0,
 	&mdeath::worm,		&mattack::none, "\
 A hideous slithering beast with a tri-\n\
 sectional mouth that opens to reveal\n\
 hundreds of writhing tongues. Most of its\n\
 enormous body is hidden underground."
 );
 FLAGS(MF_DIGS, MF_HEARS, MF_GOODHEARING, MF_DESTROYS, MF_WARM, MF_LEATHER);
 
 mon("giant worm",species_worm, 'S',	c_pink,		MS_LARGE,	"flesh",
 //  dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
 	 10, 30,100, 85,  9,  4,  5,  2,  0,  2,  0,  0, 50,  0,
 	&mdeath::worm,		&mattack::none, "\
 Half of this monster is emerging from a\n\
 hole in the ground. It looks like a huge\n\
 earthworm, but the end has split into a\n\
 large, fanged mouth."
 );
 FLAGS(MF_DIGS, MF_HEARS, MF_GOODHEARING, MF_WARM, MF_LEATHER);
 
 mon("half worm",species_worm, 's',	c_pink,		MS_MEDIUM,	"flesh",
 //	dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
 	  2, 10, 40, 80,  5,  3,  5,  0,  0,  0,  0,  0, 20,  0,
 	&mdeath::normal,	&mattack::none, "\
 A portion of a giant worm that is still alive."
 );
 FLAGS(MF_DIGS, MF_HEARS, MF_GOODHEARING, MF_WARM, MF_LEATHER);
 
+// Wild Mutants
+mon("sludge crawler",species_none, 'S',	c_dkgray,		MS_LARGE,	"none",
+//	dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
+	  15, 100, 100, 60,  7,  3,  5,  0,  12,  4,  0,  0, 300,  0,
+	&mdeath::melt,	&mattack::none, "\
+A sluglike creature, eight feet long and the width of a refrigerator, it's black \
+body glistens as it oozes it's way along the ground. Eye stalks occassionally push their \
+way out of the oily mass and look around."
+);
+FLAGS(MF_NOHEAD, MF_SEES, MF_POISON, MF_HEARS, MF_REGENERATES_50, MF_SMELLS, MF_VIS30, 
+MF_SLUDGEPROOF, MF_SLUDGETRAIL, MF_SWIMS, MF_FLAMMABLE);
+
+
 // ZOMBIES
 mon("zombie",	species_zombie, 'Z',	c_ltgreen,	MS_MEDIUM,	"flesh",
 //	dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
 	  3,100,100, 70,  8,  1,  5,  2,  1,  0,  0, 40, 50,  5,
 	&mdeath::zombie,	&mattack::bite, "\
 A human body, stumbling slowly forward on\n\
 uncertain legs, possessed with an unstoppable\n\
 rage."
 );
 FLAGS(MF_SEES, MF_HEARS, MF_SMELLS, MF_STUMBLES, MF_WARM, MF_BASHES, MF_POISON, MF_BLEED, MF_NO_BREATHE, MF_VIS40);
 CATEGORIES(MC_CLASSIC);
 
 mon("zombie cop",	species_zombie, 'Z',	c_blue,	MS_MEDIUM,	"flesh",
 //	dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
 	  3,100,100, 70,  8,  1,  5,  0,  1,  0,  0, 40, 50,  5,
 	&mdeath::zombie,	&mattack::bite, "\
 A human body, encapsulated in tough riot\n\
 armour, this zombie was clearly a cop gearing\n\
 up to fight the infection."
 );
 FLAGS(MF_SEES, MF_HEARS, MF_SMELLS, MF_STUMBLES, MF_WARM, MF_BASHES, MF_POISON, MF_BLEED, MF_NO_BREATHE, MF_VIS30);
 CATEGORIES(MC_CLASSIC);
 
 mon("shrieker zombie",species_zombie, 'Z',c_magenta,	MS_MEDIUM,	"flesh",
 //	dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
 	10,100,100, 95,  9,  1,  2,  0,  4,  0,  0, 45, 50, 10,
 	&mdeath::zombie,	&mattack::shriek, "\
 This zombie's jaw has been torn off, leaving\n\
 a gaping hole from mid-neck up."
 );

```

### The later fix (4febc76384ff90a4af0aa707925707e1fdfc2059, 84 days later): Fix funky materials for skeletons and sludge crawlers.
```
4febc76384ff90a4af0aa707925707e1fdfc2059
2013-09-26
Fix funky materials for skeletons and sludge crawlers.



diff --git a/mtypedef.cpp b/mtypedef.cpp
index 51b73c3601..87c556ab81 100644
--- a/mtypedef.cpp
+++ b/mtypedef.cpp
@@ -356,16 +356,16 @@ mon(_("half worm"),species_worm, 's', c_pink,  MS_MEDIUM, "flesh",
 A portion of a giant worm that is still alive.")
 );
 FLAGS(MF_DIGS, MF_HEARS, MF_GOODHEARING, MF_WARM, MF_LEATHER);
 
 // Wild Mutants
-mon(_("sludge crawler"),species_none, 'S', c_dkgray,  MS_LARGE, "none",
+mon(_("sludge crawler"),species_none, 'S', c_dkgray,  MS_LARGE, "flesh",
 // dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
    15, 100, 100, 60,  7,  3,  5,  0,  12,  4,  0,  0, 300,  0,
  &mdeath::melt, &mattack::none, _("\
-A sluglike creature, eight feet long and the width of a refrigerator, it's black \
-body glistens as it oozes it's way along the ground. Eye stalks occassionally push their \
+A sluglike creature, eight feet long and the width of a refrigerator, its black \
+body glistens as it oozes its way along the ground. Eye stalks occassionally push their \
 way out of the oily mass and look around.")
 );
 FLAGS(MF_NOHEAD, MF_SEES, MF_POISON, MF_HEARS, MF_REGENERATES_50, MF_SMELLS, MF_VIS30, 
 MF_SLUDGEPROOF, MF_SLUDGETRAIL, MF_SWIMS, MF_FLAMMABLE);
 
@@ -503,11 +503,11 @@ A bloated zombie that is coated with slimy\n\
 gray mold. Its flesh is translucent and gray,\n\
 and it dribbles a gray sludge from its mouth.")
 );
 FLAGS(MF_SEES, MF_HEARS, MF_SMELLS, MF_STUMBLES, MF_WARM, MF_BASHES, MF_POISON, MF_NO_BREATHE, MF_VIS30);
 
-mon(_("skeleton"), species_zombie, 'Z', c_white, MS_MEDIUM, "stone",
+mon(_("skeleton"), species_zombie, 'Z', c_white, MS_MEDIUM, "bone",
 //  dif agr mor spd msk mdi m## cut dge bsh cut itm  HP special freq
       8,100,100, 90, 10,  1,  5,  3,  2,  0, 15,  0, 40, 5,
  &mdeath::zombie, &mattack::bite, _("\
 A skeleton picked clean of all but a few\n\
 rotten scraps of flesh, somehow still in\n\

```


## base: 1bc5708:monattack.cpp

commit 1bc57089208733299d4cbf68ed440042063f594e (2013-06-11): Instead of helpfully shooting their owners in the face, friendly turrets will hold their fire if player is within a 30 degree cone of potential friendly fire 'mistakes'.
file: monattack.cpp

### The change
```
diff --git a/monattack.cpp b/monattack.cpp
index d07e5a9e56..5cd707d766 100644
--- a/monattack.cpp
+++ b/monattack.cpp
@@ -1117,95 +1117,140 @@ void mattack::fear_paralyze(game *g, monster *z)
 
 void mattack::photograph(game *g, monster *z)
 {
  int t;
  if (z->faction_id == -1 ||
      rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) > 6 ||
      !g->sees_u(z->posx, z->posy, t))
   return;
  z->sp_timeout = z->type->sp_freq;
  z->moves -= 150;
  g->add_msg("The %s takes your picture!", z->name().c_str());
 // TODO: Make the player known to the faction
  g->add_event(EVENT_ROBOT_ATTACK, int(g->turn) + rng(15, 30), z->faction_id,
               g->levx, g->levy);
 }
 
 void mattack::tazer(game *g, monster *z)
 {
  int j;
  if (rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) > 2 ||
      !g->sees_u(z->posx, z->posy, j))
   return;	// Out of range
  z->sp_timeout = z->type->sp_freq;	// Reset timer
  z->moves = -200;			// It takes a while
  g->add_msg("The %s shocks you!", z->name().c_str());
  int shock = rng(1, 5);
  g->u.hurt(g, bp_torso, 0, shock * rng(1, 3));
  g->u.moves -= shock * 20;
 }
 
+int coord2angle ( const int x, const int y, const int tgtx, const int tgty ) {
+  const double DBLRAD2DEG = 57.2957795130823f;
+  //const double PI = 3.14159265358979f;
+  const double DBLPI = 6.28318530717958f;
+  double rad = atan2 ( tgty - y, tgtx - x );
+  if ( rad < 0 ) rad = DBLPI - (0 - rad);
+  return int( rad * DBLRAD2DEG );
+}
+
 void mattack::smg(game *g, monster *z)
 {
  int t, fire_t;
- if (z->friendly != 0) { // Attacking monsters, not the player!
+ if (z->friendly != 0) {   // Attacking monsters, not the player!
   monster* target = NULL;
+  const int iff_dist=24;   // iff check triggers at this distance
+  const int iff_hangle=15; // iff safety margin (degrees). less accuracy, more paranoia
   int closest = 19;
+  int c=0;
+  int u_angle = 0;         // player angle relative to turret
+  int boo_hoo = 0;         // how many targets were passed due to IFF. Tragically.
+  bool iff_trig = false;   // player seen and within range of stray shots
+  if ( rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) < iff_dist && 
+      g->sees_u(z->posx, z->posy, t) ) {
+      iff_trig = true;
+      u_angle = coord2angle (z->posx, z->posy, g->u.posx, g->u.posy );
+  }
   for (int i = 0; i < g->z.size(); i++) {
-   int dist = rl_dist(z->posx, z->posy, g->z[i].posx, g->z[i].posy);
-   if (g->z[i].friendly == 0 && dist < closest &&
-       g->m.sees(z->posx, z->posy, g->z[i].posx, g->z[i].posy, 18, t)) {
-    target = &(g->z[i]);
-    closest = dist;
-    fire_t = t;
-   }
+    if ( g->m.sees(z->posx, z->posy, g->z[i].posx, g->z[i].posy, 18, t) ) {
+      int dist = rl_dist(z->posx, z->posy, g->z[i].posx, g->z[i].posy);
+      if (g->z[i].friendly == 0 ) {
+        bool safe_target=true;
+        if ( iff_trig ) {
+          int tangle = coord2angle (z->posx, z->posy, g->z[i].posx, g->z[i].posy );
+          int diff = abs ( u_angle - tangle );
+          if ( diff + iff_hangle > 360 || diff < iff_hangle ) {
+              safe_target=false;
+              boo_hoo++;
+          }
+          //mvprintw(c,VIEWX * 2 + 8,"tgt? %d <=> %d : %d",tangle, u_angle, diff);
+        }
+        if (dist < closest && safe_target ) {
+          target = &(g->z[i]);
+          closest = dist;
+          fire_t = t;
+        } 
+      } // else if ( advanced_software_upgrade ) {
+        // todo; make friendly && unfriendly lists, then select closest non-friendly fire target
+    }
+    c++;
   }
   z->sp_timeout = z->type->sp_freq;	// Reset timer
-  if (target == NULL) // Couldn't find any targets!
-   return;
+  if (target == NULL) {// Couldn't find any targets!
+    if(boo_hoo > 0 && g->u_see(z->posx, z->posy) ) { // because that stupid oaf was in the way!
+       if(boo_hoo > 1) {
+         g->add_msg("Pointed in your direction, the %s emits %d annoyed sounding beeps.",
+           z->name().c_str(),boo_hoo);
+       } else {
+         g->add_msg("Pointed in your direction, the %s emits an IFF warning beep.",
+           z->name().c_str(),boo_hoo);
+       }
+    }
+    return;
+  }
   z->moves = -150;			// It takes a while
   if (g->u_see(z->posx, z->posy))
    g->add_msg("The %s fires its smg!", z->name().c_str());
   npc tmp;
   tmp.name = "The " + z->name();
 
   tmp.skillLevel("smg").level(1);
   tmp.skillLevel("gun").level(0);
 
   tmp.recoil = 0;
   tmp.posx = z->posx;
   tmp.posy = z->posy;
   tmp.str_cur = 16;
   tmp.dex_cur =  6;
   tmp.per_cur =  8;
   tmp.weapon = item(g->itypes["smg_9mm"], 0);
-  tmp.weapon.curammo = dynamic_cast<it_ammo*>(g->itypes["9mm"]);
+  tmp.weapon.curammo = dynamic_cast<it_ammo*>(g->itypes["9mm_blank"]);
   tmp.weapon.charges = 10;
   std::vector<point> traj = line_to(z->posx, z->posy,
                                     target->posx, target->posy, fire_t);
   g->fire(tmp, target->posx, target->posy, traj, true);
 
   return;
  }
 
 // Not friendly; hence, firing at the player
  if (rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) > 24 ||
      !g->sees_u(z->posx, z->posy, t))
   return;
  z->sp_timeout = z->type->sp_freq;	// Reset timer
 
  if (!z->has_effect(ME_TARGETED)) {
   g->sound(z->posx, z->posy, 6, "beep-beep-beep!");
   z->add_effect(ME_TARGETED, 8);
   z->moves -= 100;
   return;
  }
  z->moves = -150;			// It takes a while
 
  if (g->u_see(z->posx, z->posy))
   g->add_msg("The %s fires its smg!", z->name().c_str());
 // Set up a temporary player to fire this gun
  npc tmp;
  tmp.name = "The " + z->name();
 
  tmp.skillLevel("smg").level(1);
  tmp.skillLevel("gun").level(0);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

int coord2angle ( const int x, const int y, const int tgtx, const int tgty ) {
  const double DBLRAD2DEG = 57.2957795130823f;
  //const double PI = 3.14159265358979f;
  const double DBLPI = 6.28318530717958f;
  double rad = atan2 ( tgty - y, tgtx - x );
  if ( rad < 0 ) rad = DBLPI - (0 - rad);
  return int( rad * DBLRAD2DEG );
}

  return int( rad * DBLRAD2DEG );
}

void mattack::smg(game *g, monster *z)
{
 int t, fire_t;
 if (z->friendly != 0) {   // Attacking monsters, not the player!
  monster* target = NULL;
  const int iff_dist=24;   // iff check triggers at this distance
  const int iff_hangle=15; // iff safety margin (degrees). less accuracy, more paranoia
  int closest = 19;
  int c=0;
  int u_angle = 0;         // player angle relative to turret
  int boo_hoo = 0;         // how many targets were passed due to IFF. Tragically.
  bool iff_trig = false;   // player seen and within range of stray shots
  if ( rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) < iff_dist && 
      g->sees_u(z->posx, z->posy, t) ) {
      iff_trig = true;
      u_angle = coord2angle (z->posx, z->posy, g->u.posx, g->u.posy );
  }
  for (int i = 0; i < g->z.size(); i++) {
    if ( g->m.sees(z->posx, z->posy, g->z[i].posx, g->z[i].posy, 18, t) ) {
      int dist = rl_dist(z->posx, z->posy, g->z[i].posx, g->z[i].posy);
      if (g->z[i].friendly == 0 ) {
        bool safe_target=true;
        if ( iff_trig ) {
          int tangle = coord2angle (z->posx, z->posy, g->z[i].posx, g->z[i].posy );
          int diff = abs ( u_angle - tangle );
          if ( diff + iff_hangle > 360 || diff < iff_hangle ) {
              safe_target=false;
              boo_hoo++;
          }
          //mvprintw(c,VIEWX * 2 + 8,"tgt? %d <=> %d : %d",tangle, u_angle, diff);
        }
        if (dist < closest && safe_target ) {
          target = &(g->z[i]);
          closest = dist;
          fire_t = t;
        } 
      } // else if ( advanced_software_upgrade ) {
        // todo; make friendly && unfriendly lists, then select closest non-friendly fire target
    }
    c++;
  }
  z->sp_timeout = z->type->sp_freq;	// Reset timer
  if (target == NULL) {// Couldn't find any targets!
    if(boo_hoo > 0 && g->u_see(z->posx, z->posy) ) { // because that stupid oaf was in the way!
       if(boo_hoo > 1) {
         g->add_msg("Pointed in your direction, the %s emits %d annoyed sounding beeps.",
           z->name().c_str(),boo_hoo);
       } else {
         g->add_msg("Pointed in your direction, the %s emits an IFF warning beep.",
           z->name().c_str(),boo_hoo);
       }
    }
    return;
  }
  z->moves = -150;			// It takes a while
  if (g->u_see(z->posx, z->posy))
   g->add_msg("The %s fires its smg!", z->name().c_str());
  npc tmp;
  tmp.name = "The " + z->name();

  tmp.skillLevel("smg").level(1);
  tmp.skillLevel("gun").level(0);

  tmp.recoil = 0;
  tmp.posx = z->posx;
  tmp.posy = z->posy;
  tmp.str_cur = 16;
  tmp.dex_cur =  6;
  tmp.per_cur =  8;
  tmp.weapon = item(g->itypes["smg_9mm"], 0);
  tmp.weapon.curammo = dynamic_cast<it_ammo*>(g->itypes["9mm_blank"]);
  tmp.weapon.charges = 10;
  std::vector<point> traj = line_to(z->posx, z->posy,
                                    target->posx, target->posy, fire_t);
  g->fire(tmp, target->posx, target->posy, traj, true);

  return;
 }

// Not friendly; hence, firing at the player
 if (rl_dist(z->posx, z->posy, g->u.posx, g->u.posy) > 24 ||
     !g->sees_u(z->posx, z->posy, t))
  return;
 z->sp_timeout = z->type->sp_freq;	// Reset timer

 if (!z->has_effect(ME_TARGETED)) {
  g->sound(z->posx, z->posy, 6, "beep-beep-beep!");
  z->add_effect(ME_TARGETED, 8);
  z->moves -= 100;
  return;
 }
 z->moves = -150;			// It takes a while

 if (g->u_see(z->posx, z->posy))
  g->add_msg("The %s fires its smg!", z->name().c_str());
// Set up a temporary player to fire this gun
 npc tmp;
 tmp.name = "The " + z->name();

 tmp.skillLevel("smg").level(1);
 tmp.skillLevel("gun").level(0);

 tmp.recoil = 0;
 tmp.posx = z->posx;
 tmp.posy = z->posy;
 tmp.str_cur = 16;
 tmp.dex_cur =  6;
 tmp.per_cur =  8;
 tmp.weapon = item(g->itypes["smg_9mm"], 0);
 tmp.weapon.curammo = dynamic_cast<it_ammo*>(g->itypes["9mm"]);
 tmp.weapon.charges = 10;
 std::vector<point> traj = line_to(z->posx, z->posy, g->u.posx, g->u.posy, t);
 g->fire(tmp, g->u.posx, g->u.posy, traj, true);
 z->add_effect(ME_TARGETED, 3);
}

```

### The later fix (721846b882d1b5cc32e0dddb94631173dcbc44ad, 119 days later): Fix ambiguous calls to math functions in VC++ headers
```
721846b882d1b5cc32e0dddb94631173dcbc44ad
2013-10-08
Fix ambiguous calls to math functions in VC++ headers



diff --git a/monattack.cpp b/monattack.cpp
index 071cbf88f5..e1f05e574f 100644
--- a/monattack.cpp
+++ b/monattack.cpp
@@ -1219,11 +1219,11 @@ void mattack::tazer(game *g, monster *z)
 
 int coord2angle ( const int x, const int y, const int tgtx, const int tgty ) {
   const double DBLRAD2DEG = 57.2957795130823f;
   //const double PI = 3.14159265358979f;
   const double DBLPI = 6.28318530717958f;
-  double rad = atan2 ( tgty - y, tgtx - x );
+  double rad = atan2 ( static_cast<double>(tgty - y), static_cast<double>(tgtx - x) );
   if ( rad < 0 ) rad = DBLPI - (0 - rad);
   return int( rad * DBLRAD2DEG );
 }
 
 void mattack::smg(game *g, monster *z)

```


## base: 65bf26d:item.cpp

commit 65bf26d20f6140fa69ed292f8e827b314efb7874 (2014-12-12): Move the unread chapters number into an entry in item::item_vars.
file: src/item.cpp

### The change
```
diff --git a/src/item.cpp b/src/item.cpp
index 07bccc671c..909dc60bf3 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -51,63 +51,60 @@ item::item(const std::string new_type, unsigned int turn, bool rand, const hande
     if( type->is_ammo() ) {
         it_ammo* ammo = dynamic_cast<it_ammo*>(type);
         charges = ammo->count;
     }
     if( type->is_food() ) {
         it_comest* comest = dynamic_cast<it_comest*>(type);
         active = true;
         if( comest->count_by_charges() ) {
             if (rand && comest->rand_charges.size() > 1) {
                 int charge_roll = rng(1, comest->rand_charges.size() - 1);
                 charges = rng(comest->rand_charges[charge_roll - 1], comest->rand_charges[charge_roll]);
             } else {
                 charges = comest->charges;
             }
         }
     }
     if( type->is_tool() ) {
         it_tool* tool = dynamic_cast<it_tool*>(type);
         if( tool->max_charges != 0 ) {
             if (rand && tool->rand_charges.size() > 1) {
                 int charge_roll = rng(1, tool->rand_charges.size() - 1);
                 charges = rng(tool->rand_charges[charge_roll - 1], tool->rand_charges[charge_roll]);
             } else {
                 charges = tool->def_charges;
             }
             if (tool->ammo != "NULL") {
                 curammo = dynamic_cast<it_ammo*>(find_type(default_ammo(tool->ammo)));
             }
         }
     }
-    if( type->book ) {
-        charges = type->book->chapters;
-    }
     if( type->is_gunmod() ) {
         if( type->id == "spare_mag" || type->item_tags.count( "MODE_AUX" ) ) {
             charges = 0;
         }
     }
     if( type->armor ) {
         if( handed != NONE ) {
             make_handed( handed );
         } else {
             if( one_in( 2 ) ) {
                 make_handed( LEFT );
             } else {
                 make_handed( RIGHT );
             }
         }
     }
     if( type->is_var_veh_part() ) {
         it_var_veh_part* varcarpart = dynamic_cast<it_var_veh_part*>(type);
         bigness= rng( varcarpart->min_bigness, varcarpart->max_bigness);
     }
     if( !type->snippet_category.empty() ) {
         note = SNIPPET.assign( type->snippet_category );
     }
 }
 
 void item::make_corpse(const std::string new_type, mtype* mt, unsigned int turn)
 {
     bool isReviveSpecial = one_in(20);
     init();
     active = mt->has_flag(MF_REVIVES)? true : false;
@@ -847,60 +844,67 @@ std::string item::info(bool showtext, std::vector<iteminfo> *dump, bool debug) c
             dump->push_back(iteminfo("BOOK", _("Just for fun.")));
         }
         if (book->req == 0) {
             dump->push_back(iteminfo("BOOK", _("It can be understood by beginners.")));
         }
         if( g->u.has_identified( type->id ) ) {
             if( book->type ) {
                 dump->push_back(iteminfo("BOOK", "",
                                          string_format(_("Can bring your %s skill to <num>"),
                                                        book->type->name().c_str()), book->level));
 
                 if( book->req != 0 ){
                     dump->push_back(iteminfo("BOOK", "",
                                              string_format(_("Requires %s level <num> to understand."),
                                                            book->type->name().c_str()),
                                              book->req, true, "", true, true));
                 }
             }
 
             dump->push_back(iteminfo("BOOK", "", _("Requires intelligence of <num> to easily read."),
                                      book->intel, true, "", true, true));
             if (book->fun != 0) {
                 dump->push_back(iteminfo("BOOK", "",
                                          _("Reading this book affects your morale by <num>"),
                                          book->fun, true, (book->fun > 0 ? "+" : "")));
             }
             dump->push_back(iteminfo("BOOK", "", ngettext("This book takes <num> minute to read.",
                                                           "This book takes <num> minutes to read.",
                                                           book->time),
                                      book->time, true, "", true, true));
+            if( book->chapters > 0 ) {
+                const int unread = get_remaining_chapters( g->u );
+                dump->push_back( iteminfo( "BOOK", "", ngettext( "This book has <num> unread chapters.",
+                                                                 "This book has <num> unread chapter.",
+                                                                 unread ),
+                                           unread ) );
+            }
 
             if (!(book->recipes.empty())) {
                 std::string recipes = "";
                 size_t index = 1;
                 for( auto iter = book->recipes.begin();
                      iter != book->recipes.end(); ++iter, ++index ) {
                     if(g->u.knows_recipe(iter->first)) {
                         recipes += "<color_ltgray>";
                     }
                     recipes += nname( iter->first->result, 1 );
                     if(g->u.knows_recipe(iter->first)) {
                         recipes += "</color>";
                     }
                     if(index == book->recipes.size() - 1) {
                         recipes += _(" and "); // Who gives a fuck about an oxford comma?
                     } else if(index != book->recipes.size()) {
                         recipes += _(", ");
                     }
                 }
                 std::string recipe_line = string_format(
                     ngettext("This book contains %1$d crafting recipe: %2$s",
                              "This book contains %1$d crafting recipes: %2$s", book->recipes.size()),
                     book->recipes.size(), recipes.c_str());
                 dump->push_back(iteminfo("DESCRIPTION", "--"));
                 dump->push_back(iteminfo("DESCRIPTION", recipe_line));
             }
         } else {
             dump->push_back(iteminfo("BOOK", _("You need to read this book to see its contents.")));
         }
 
@@ -1631,60 +1635,62 @@ std::string item::tname( unsigned int quantity, bool with_prefix ) const
         // in their name, also food is active while it rots.
         ret << _( " (active)" );
     }
 
     tagtext = ret.str();
 
     ret.str("");
 
     //~ This is a string to construct the item name as it is displayed. This format string has been added for maximum flexibility. The strings are: %1$s: Damage text (eg. “bruised”). %2$s: burn adjectives (eg. “burnt”). %3$s: sided adjectives (eg. "left"). %4$s: tool modifier text (eg. “atomic”). %5$s: vehicle part text (eg. “3.8-Liter”). $6$s: main item text (eg. “apple”). %7$s: tags (eg. “ (wet) (fits)”).
     ret << string_format(_("%1$s%2$s%3$s%4$s%5$s%6$s%7$s"), damtext.c_str(), burntext.c_str(),
                          sidedtext.c_str(), toolmodtext.c_str(), vehtext.c_str(), maintext.c_str(),
                          tagtext.c_str());
 
     static const std::string const_str_item_note("item_note");
     if( item_vars.find(const_str_item_note) != item_vars.end() ) {
         //~ %s is an item name. This style is used to denote items with notes.
         return string_format(_("*%s*"), ret.str().c_str());
     } else {
         return ret.str();
     }
 }
 
 std::string item::display_name(unsigned int quantity) const
 {
     // Show count of contents (e.g. amount of liquid in container)
     // or usages remaining, even if 0 (e.g. uses remaining in charcoal smoker).
     if (contents.size() == 1 && contents[0].charges > 0) {
         return string_format("%s (%d)", tname(quantity).c_str(), contents[0].charges);
     } else if( already_used_by_player( g->u ) ) {
         return string_format( _( "%s (used)" ), tname( quantity ).c_str() );
+    } else if( is_book() && get_chapters() > 0 ) {
+        return string_format( "%s (%d)", tname( quantity ).c_str(), get_remaining_chapters( g->u ) );
     } else if (charges >= 0 && !has_flag("NO_AMMO")) {
         return string_format("%s (%d)", tname(quantity).c_str(), charges);
     } else {
         return tname(quantity);
     }
 }
 
 nc_color item::color() const
 {
     if( is_null() )
         return c_black;
     if ( corpse != NULL && typeId() == "corpse" ) {
         return corpse->color;
     }
     return type->color;
 }
 
 int item::price() const
 {
     if( is_null() ) {
         return 0;
     }
 
     int ret = type->price;
     if( rotten() ) {
         // better price here calculation? No value at all?
         ret = type->price / 10;
     }
     if( damage > 0 ) {
         // maximal damage is 4, maximal reduction is 1/10 of the value.
@@ -2729,60 +2735,85 @@ bool item::is_funnel_container(int &bigger_than) const
         bigger_than = type->container->contains;
         return true;
     }
     return false;
 }
 
 bool item::is_tool() const
 {
     if( is_null() )
         return false;
 
     return type->is_tool();
 }
 
 bool item::is_software() const
 {
     if( is_null() )
         return false;
 
     return type->is_software();
 }
 
 bool item::is_artifact() const
 {
     if( is_null() )
         return false;
 
     return type->is_artifact();
 }
 
+int item::get_chapters() const
+{
+    if( !type->book ) {
+        return 0;
+    }
+    return type->book->chapters;
+}
+
+int item::get_remaining_chapters( const player &u ) const
+{
+    const auto var = string_format( "remaining-chapters-%d", u.getID() );
+    const auto iter = item_vars.find( var );
+    if( iter == item_vars.end() ) {
+        return get_chapters();
+    }
+    return atoi( iter->second.c_str() );
+}
+
+void item::mark_chapter_as_read( const player &u )
+{
+    const int remain = std::max( 0, get_remaining_chapters( u ) - 1 );
+    const auto var = string_format( "remaining-chapters-%d", u.getID() );
+    item_vars[var] = string_format( "%d", remain );
+}
+
 const material_type &item::get_random_material() const
 {
     if( type->materials.empty() ) {
         return *material_type::find_material( "null" );
     }
     const auto chosen_mat_id = type->materials[rng( 0, type->materials.size() - 1 )];
     return *material_type::find_material( chosen_mat_id );
 }
 
 const material_type &item::get_base_material() const
 {
     if( type->materials.empty() ) {
         return *material_type::find_material( "null" );
     }
     return *material_type::find_material( type->materials.front() );
 }
 
 bool item::operator<(const item& other) const
 {
     const item_category &cat_a = get_category();
     const item_category &cat_b = other.get_category();
     if(cat_a != cat_b) {
         return cat_a < cat_b;
     } else {
         const item *me = is_container() && !contents.empty() ? &contents[0] : this;
         const item *rhs = other.is_container() && !other.contents.empty() ? &other.contents[0] : &other;
 
         if (me->type->id == rhs->type->id)
         {
             return me->charges < rhs->charges;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        return string_format( _( "%s (used)" ), tname( quantity ).c_str() );
    } else if( is_book() && get_chapters() > 0 ) {
        return string_format( "%s (%d)", tname( quantity ).c_str(), get_remaining_chapters( g->u ) );
    } else if (charges >= 0 && !has_flag("NO_AMMO")) {
        return string_format("%s (%d)", tname(quantity).c_str(), charges);
    } else {
        return tname(quantity);
    }
}

nc_color item::color() const
{
    if( is_null() )
        return c_black;
    if ( corpse != NULL && typeId() == "corpse" ) {
        return corpse->color;
    }
    return type->color;
}

int item::price() const
{
    if( is_null() ) {
        return 0;
    }

    int ret = type->price;
    if( rotten() ) {
        // better price here calculation? No value at all?
        ret = type->price / 10;
    }
    if( damage > 0 ) {
        // maximal damage is 4, maximal reduction is 1/10 of the value.
        ret -= ret * static_cast<double>( damage ) / 40;
    }
    // The price from the json data is for the default-sized stack, like the volume
    // calculation.
    if( count_by_charges() || made_of( LIQUID ) ) {
        ret = ret * charges / static_cast<double>( max_charges() );
    }
    const it_tool* ttype = dynamic_cast<const it_tool*>( type );
    if( curammo != nullptr && charges > 0 ) {
        item tmp( curammo->id, 0 );
        tmp.charges = charges;
        ret += tmp.price();
    } else if( ttype != nullptr && curammo == nullptr ) {
        if( charges > 0 && ttype->ammo != "NULL" ) {
            // Tools sometimes don't have a curammo, when they should, e.g. flashlight
            // that has been reloaded, apparently item::reload does not set curammo for tools.
            item tmp( default_ammo( ttype->ammo ), 0 );
            tmp.charges = charges;
            ret += tmp.price();
        } else if( ttype->def_charges > 0 && ttype->ammo == "NULL" ) {
            // If the tool uses specific ammo (like gasoline) it is handled above.
            // This case is for tools that have no ammo, but charges (e.g. spray can)
            // Full value when charges == default charges, otherwise scaled down
            // (e.g. half price for half full spray).
            ret = ret * charges / static_cast<double>( ttype->def_charges );
        }

        return string_format( "%s (%d)", tname( quantity ).c_str(), get_remaining_chapters( g->u ) );
    } else if (charges >= 0 && !has_flag("NO_AMMO")) {
        return string_format("%s (%d)", tname(quantity).c_str(), charges);
    } else {
        return tname(quantity);
    }
}

nc_color item::color() const
{
    if( is_null() )
        return c_black;
    if ( corpse != NULL && typeId() == "corpse" ) {
        return corpse->color;
    }
    return type->color;
}

int item::price() const
{
    if( is_null() ) {
        return 0;
    }

    int ret = type->price;
    if( rotten() ) {
        // better price here calculation? No value at all?
        ret = type->price / 10;
    }
    if( damage > 0 ) {
        // maximal damage is 4, maximal reduction is 1/10 of the value.
        ret -= ret * static_cast<double>( damage ) / 40;
    }
    // The price from the json data is for the default-sized stack, like the volume
    // calculation.
    if( count_by_charges() || made_of( LIQUID ) ) {
        ret = ret * charges / static_cast<double>( max_charges() );
    }
    const it_tool* ttype = dynamic_cast<const it_tool*>( type );
    if( curammo != nullptr && charges > 0 ) {
        item tmp( curammo->id, 0 );
        tmp.charges = charges;
        ret += tmp.price();
    } else if( ttype != nullptr && curammo == nullptr ) {
        if( charges > 0 && ttype->ammo != "NULL" ) {
            // Tools sometimes don't have a curammo, when they should, e.g. flashlight
            // that has been reloaded, apparently item::reload does not set curammo for tools.
            item tmp( default_ammo( ttype->ammo ), 0 );
            tmp.charges = charges;
            ret += tmp.price();
        } else if( ttype->def_charges > 0 && ttype->ammo == "NULL" ) {
            // If the tool uses specific ammo (like gasoline) it is handled above.
            // This case is for tools that have no ammo, but charges (e.g. spray can)
            // Full value when charges == default charges, otherwise scaled down
            // (e.g. half price for half full spray).
            ret = ret * charges / static_cast<double>( ttype->def_charges );
        }

    return get_disassemble_recipe(typeId()) != NULL;
}

bool item::is_funnel_container(int &bigger_than) const
{
    if ( ! is_watertight_container() ) {
        return false;
    }

        return get_chapters();
    }
    return atoi( iter->second.c_str() );
}

void item::mark_chapter_as_read( const player &u )
{
    const int remain = std::max( 0, get_remaining_chapters( u ) - 1 );
    const auto var = string_format( "remaining-chapters-%d", u.getID() );
    item_vars[var] = string_format( "%d", remain );
}

const material_type &item::get_random_material() const
{
    if( type->materials.empty() ) {
        return *material_type::find_material( "null" );
    }
    const auto chosen_mat_id = type->materials[rng( 0, type->materials.size() - 1 )];
    return *material_type::find_material( chosen_mat_id );
}

const material_type &item::get_base_material() const
{
    if( type->materials.empty() ) {
        return *material_type::find_material( "null" );
    }
    return *material_type::find_material( type->materials.front() );
}

bool item::operator<(const item& other) const
{
    const item_category &cat_a = get_category();
    const item_category &cat_b = other.get_category();
    if(cat_a != cat_b) {
        return cat_a < cat_b;
    } else {
        const item *me = is_container() && !contents.empty() ? &contents[0] : this;
        const item *rhs = other.is_container() && !other.contents.empty() ? &other.contents[0] : &other;

        if (me->type->id == rhs->type->id)
        {
            return me->charges < rhs->charges;
        }

    return atoi( iter->second.c_str() );
}

void item::mark_chapter_as_read( const player &u )
{
    const int remain = std::max( 0, get_remaining_chapters( u ) - 1 );
    const auto var = string_format( "remaining-chapters-%d", u.getID() );
    item_vars[var] = string_format( "%d", remain );
}

const material_type &item::get_random_material() const
{
    if( type->materials.empty() ) {
        return *material_type::find_material( "null" );
    }

```

### The later fix (2ff29b85f284d785a6b122c66f31c0b1c38634aa, 38 days later): Fixes plural re: unread book chapters.
```
2ff29b85f284d785a6b122c66f31c0b1c38634aa
2015-01-19
Fixes plural re: unread book chapters.



diff --git a/src/item.cpp b/src/item.cpp
index fd91b10f05..15033849d7 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -982,12 +982,12 @@ std::string item::info(bool showtext, std::vector<iteminfo> *dump, bool debug) c
                                                           "This book takes <num> minutes to read.",
                                                           book->time),
                                      book->time, true, "", true, true));
             if( book->chapters > 0 ) {
                 const int unread = get_remaining_chapters( g->u );
-                dump->push_back( iteminfo( "BOOK", "", ngettext( "This book has <num> unread chapters.",
-                                                                 "This book has <num> unread chapter.",
+                dump->push_back( iteminfo( "BOOK", "", ngettext( "This book has <num> unread chapter.",
+                                                                 "This book has <num> unread chapters.",
                                                                  unread ),
                                            unread ) );
             }
 
             if (!(book->recipes.empty())) {

```


## base: 8114226:iuse_actor.cpp

commit 8114226d214f1132fb62f2cd70445eb8161ac184 (2019-05-25): add cast_spell iuse_actor
file: src/iuse_actor.cpp

### The change
```
diff --git a/src/iuse_actor.cpp b/src/iuse_actor.cpp
index 9ff807b83d..097f542f46 100644
--- a/src/iuse_actor.cpp
+++ b/src/iuse_actor.cpp
@@ -2224,60 +2224,111 @@ int learn_spell_actor::use( player &p, item &, bool, const tripoint & ) const
         "", // reserved for "until you gain a spell level" option [0]
         "learn"
     }; // [1]
     study_spell.values = { 0, 0, 0 };
     if( knows_spell ) {
         study_spell.str_values[1] = "study";
         const int study_time = uilist( _( "Spend how long studying?" ), {
             { 30000, true, -1, _( "30 minutes" ) },
             { 60000, true, -1, _( "1 hour" ) },
             { 120000, true, -1, _( "2 hours" ) },
             { 240000, true, -1, _( "4 hours" ) },
             { 480000, true, -1, _( "8 hours" ) },
             { 10100, true, -1, _( "Until you gain a spell level" ) }
         } );
         if( study_time <= 0 ) {
             return 0;
         }
         study_spell.moves_total = study_time;
     }
     study_spell.moves_left = study_spell.moves_total;
     if( study_spell.moves_total == 10100 ) {
         study_spell.str_values[0] = "gain_level";
         study_spell.values[0]; // reserved for xp
         study_spell.values[1] = p.magic.get_spell( spell_id( spells[action] ) ).get_level() + 1;
     }
     study_spell.name = spells[action];
     p.assign_activity( study_spell, false );
     return 0;
 }
 
+iuse_actor *cast_spell_actor::clone() const
+{
+    return new cast_spell_actor( *this );
+}
+
+void cast_spell_actor::load( JsonObject &obj )
+{
+    no_fail = obj.get_bool( "no_fail" );
+    item_spell = spell_id( obj.get_string( "spell_id" ) );
+    spell_level = obj.get_int( "level" );
+}
+
+void cast_spell_actor::info( const item &, std::vector<iteminfo> &dump ) const
+{
+    const std::string message = string_format( _( "This item casts %s at level %i." ),
+                                item_spell.c_str(),
+                                spell_level );
+    dump.emplace_back( "DESCRIPTION", message );
+    if( no_fail ) {
+        dump.emplace_back( "DESCRIPTION", _( "This item never fails." ) );
+    }
+}
+
+int cast_spell_actor::use( player &p, item &itm, bool, const tripoint & ) const
+{
+    spell casting = spell( spell_id( item_spell ) );
+    int charges = itm.type->charges_to_use();
+
+    player_activity cast_spell( activity_id( "ACT_SPELLCASTING" ), casting.casting_time() );
+    // [0] this is used as a spell level override for items casting spells
+    cast_spell.values.emplace_back( spell_level );
+    if( no_fail ) {
+        // [1] if this value is 1, the spell never fails
+        cast_spell.values.emplace_back( 1 );
+    } else {
+        // [1]
+        cast_spell.values.emplace_back( 0 );
+    }
+    cast_spell.name = casting.id().c_str();
+    if( itm.has_flag( "USE_PLAYER_ENERGY" ) ) {
+        // [2] this value overrides the mana cost if set to 0
+        cast_spell.values.emplace_back( 1 );
+        charges = 0;
+    } else {
+        // [2]
+        cast_spell.values.emplace_back( 0 );
+    }
+    p.assign_activity( cast_spell, false );
+    return charges;
+}
+
 iuse_actor *holster_actor::clone() const
 {
     return new holster_actor( *this );
 }
 
 void holster_actor::load( JsonObject &obj )
 {
     holster_prompt = obj.get_string( "holster_prompt", "" );
     holster_msg = obj.get_string( "holster_msg", "" );
     assign( obj, "max_volume", max_volume );
     if( !assign( obj, "min_volume", min_volume ) ) {
         min_volume = max_volume / 3;
     }
 
     assign( obj, "max_weight", max_weight );
     multi      = obj.get_int( "multi",      multi );
     draw_cost  = obj.get_int( "draw_cost",  draw_cost );
 
     auto tmp = obj.get_string_array( "skills" );
     std::transform( tmp.begin(), tmp.end(), std::back_inserter( skills ),
     []( const std::string & elem ) {
         return skill_id( elem );
     } );
 
     flags = obj.get_string_array( "flags" );
 }
 
 bool holster_actor::can_holster( const item &obj ) const
 {
     if( obj.volume() > max_volume || obj.volume() < min_volume ) {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    player_activity study_spell( activity_id( "ACT_STUDY_SPELL" ),
                                 p.magic.time_to_learn_spell( p, spells[action] ) );
    study_spell.str_values = {
        "", // reserved for "until you gain a spell level" option [0]
        "learn"
    }; // [1]

    player_activity cast_spell( activity_id( "ACT_SPELLCASTING" ), casting.casting_time() );
    // [0] this is used as a spell level override for items casting spells
    cast_spell.values.emplace_back( spell_level );
    if( no_fail ) {
        // [1] if this value is 1, the spell never fails
        cast_spell.values.emplace_back( 1 );
    } else {
        // [1]
        cast_spell.values.emplace_back( 0 );
    }

```

### The later fix (6ecc618f40f23e531144fdc6d7da06b6ce0e80f9, 59 days later): minor Magiclysm bugfixes (#32553)
```
6ecc618f40f23e531144fdc6d7da06b6ce0e80f9
2019-07-23
minor Magiclysm bugfixes (#32553)

* Magiclysm: check position for creature before summoning

* traits get spells at the correct level

* spell use actions give the spell name instead of id


diff --git a/src/iuse_actor.cpp b/src/iuse_actor.cpp
index 13c4ac71e8..972bb48d99 100644
--- a/src/iuse_actor.cpp
+++ b/src/iuse_actor.cpp
@@ -2305,11 +2305,11 @@ void cast_spell_actor::load( JsonObject &obj )
 }
 
 void cast_spell_actor::info( const item &, std::vector<iteminfo> &dump ) const
 {
     const std::string message = string_format( _( "This item casts %s at level %i." ),
-                                item_spell.c_str(),
+                                _( item_spell->name ),
                                 spell_level );
     dump.emplace_back( "DESCRIPTION", message );
     if( no_fail ) {
         dump.emplace_back( "DESCRIPTION", _( "This item never fails." ) );
     }

```


## base: 2120a0e:game.cpp

commit 2120a0e97b9956943744cc6d3dc51e14ea38fc76 (2019-07-15): Make surgery a player_activity (#31763)
file: src/game.cpp

### The change
```
diff --git a/src/game.cpp b/src/game.cpp
index edb7f07328..c7a6f14a25 100644
--- a/src/game.cpp
+++ b/src/game.cpp
@@ -176,60 +176,61 @@ const species_id PLANT( "PLANT" );
 
 const efftype_id effect_adrenaline_mycus( "adrenaline_mycus" );
 const efftype_id effect_alarm_clock( "alarm_clock" );
 const efftype_id effect_amigara( "amigara" );
 const efftype_id effect_assisted( "assisted" );
 const efftype_id effect_blind( "blind" );
 const efftype_id effect_boomered( "boomered" );
 const efftype_id effect_bouldering( "bouldering" );
 const efftype_id effect_contacts( "contacts" );
 const efftype_id effect_controlled( "controlled" );
 const efftype_id effect_deaf( "deaf" );
 const efftype_id effect_docile( "docile" );
 const efftype_id effect_downed( "downed" );
 const efftype_id effect_drunk( "drunk" );
 const efftype_id effect_emp( "emp" );
 const efftype_id effect_evil( "evil" );
 const efftype_id effect_flu( "flu" );
 const efftype_id effect_glowing( "glowing" );
 const efftype_id effect_hot( "hot" );
 const efftype_id effect_infected( "infected" );
 const efftype_id effect_laserlocked( "laserlocked" );
 const efftype_id effect_no_sight( "no_sight" );
 const efftype_id effect_onfire( "onfire" );
 const efftype_id effect_pacified( "pacified" );
 const efftype_id effect_pet( "pet" );
 const efftype_id effect_relax_gas( "relax_gas" );
 const efftype_id effect_sleep( "sleep" );
 const efftype_id effect_stunned( "stunned" );
 const efftype_id effect_teleglow( "teleglow" );
 const efftype_id effect_tetanus( "tetanus" );
+const efftype_id effect_under_op( "under_operation" );
 const efftype_id effect_visuals( "visuals" );
 const efftype_id effect_winded( "winded" );
 const efftype_id effect_ridden( "ridden" );
 const efftype_id effect_riding( "riding" );
 const efftype_id effect_has_bag( "has_bag" );
 const efftype_id effect_harnessed( "harnessed" );
 
 static const bionic_id bio_remote( "bio_remote" );
 
 static const trait_id trait_GRAZER( "GRAZER" );
 static const trait_id trait_ILLITERATE( "ILLITERATE" );
 static const trait_id trait_INFIMMUNE( "INFIMMUNE" );
 static const trait_id trait_INFRESIST( "INFRESIST" );
 static const trait_id trait_LEG_TENT_BRACE( "LEG_TENT_BRACE" );
 static const trait_id trait_M_IMMUNE( "M_IMMUNE" );
 static const trait_id trait_PARKOUR( "PARKOUR" );
 static const trait_id trait_RUMINANT( "RUMINANT" );
 static const trait_id trait_VINES2( "VINES2" );
 static const trait_id trait_VINES3( "VINES3" );
 
 const trap_str_id tr_unfinished_construction( "tr_unfinished_construction" );
 
 static const faction_id your_followers( "your_followers" );
 
 void intro();
 
 #if defined(__ANDROID__)
 extern std::map<std::string, std::list<input_event>> quick_shortcuts_map;
 extern bool add_best_key_for_action_to_quick_shortcuts( action_id action,
         const std::string &category, bool back );
@@ -4247,61 +4248,62 @@ void game::monmove()
             !critter.is_hallucination() ) {
             u.charge_power( -25 );
             add_msg( m_warning, _( "Your motion alarm goes off!" ) );
             cancel_activity_or_ignore_query( distraction_type::motion_alarm,
                                              _( "Your motion alarm goes off!" ) );
             if( u.has_effect( efftype_id( "sleep" ) ) ) {
                 u.wake_up();
             }
         }
     }
 
     cleanup_dead();
 
     // The remaining monsters are all alive, but may be outside of the reality bubble.
     // If so, despawn them. This is not the same as dying, they will be stored for later and the
     // monster::die function is not called.
     for( monster &critter : all_monsters() ) {
         if( critter.posx() < 0 - ( MAPSIZE_X ) / 6 ||
             critter.posy() < 0 - ( MAPSIZE_Y ) / 6 ||
             critter.posx() > ( MAPSIZE_X * 7 ) / 6 ||
             critter.posy() > ( MAPSIZE_Y * 7 ) / 6 ) {
             despawn_monster( critter );
         }
     }
 
     // Now, do active NPCs.
     for( npc &guy : g->all_npcs() ) {
         int turns = 0;
         m.creature_in_field( guy );
         guy.process_turn();
-        while( !guy.is_dead() && !guy.in_sleep_state() && guy.moves > 0 && turns < 10 ) {
+        while( !guy.is_dead() && ( !guy.in_sleep_state() || guy.has_effect( effect_under_op ) ) &&
+               guy.moves > 0 && turns < 10 ) {
             int moves = guy.moves;
             guy.move();
             if( moves == guy.moves ) {
                 // Count every time we exit npc::move() without spending any moves.
                 turns++;
             }
 
             // Turn on debug mode when in infinite loop
             // It has to be done before the last turn, otherwise
             // there will be no meaningful debug output.
             if( turns == 9 ) {
                 debugmsg( "NPC %s entered infinite loop. Turning on debug mode",
                           guy.name );
                 debug_mode = true;
             }
         }
 
         // If we spun too long trying to decide what to do (without spending moves),
         // Invoke cranial detonation to prevent an infinite loop.
         if( turns == 10 ) {
             add_msg( _( "%s's brain explodes!" ), guy.name );
             guy.die( nullptr );
         }
 
         if( !guy.is_dead() ) {
             guy.process_active_items();
             guy.npc_update_body();
         }
     }
     cleanup_dead();

```

### The later fix (27d66a772f4e19e66580c250a1304e0c1a11118f, 19 days later): Fix NPC under operation teleporting away (#32769)
```
27d66a772f4e19e66580c250a1304e0c1a11118f
2019-08-03
Fix NPC under operation teleporting away (#32769)

* check activity not effect
* Don't hurt npc on leaving the bubble
* Autodoc checks for activity
* Keep NPC under anesthesia through the operation
* check for inbound
* only remove under_op when operation is finished

diff --git a/src/game.cpp b/src/game.cpp
index 45f9561a73..a7c6f5a098 100644
--- a/src/game.cpp
+++ b/src/game.cpp
@@ -202,11 +202,10 @@ const efftype_id effect_pet( "pet" );
 const efftype_id effect_relax_gas( "relax_gas" );
 const efftype_id effect_sleep( "sleep" );
 const efftype_id effect_stunned( "stunned" );
 const efftype_id effect_teleglow( "teleglow" );
 const efftype_id effect_tetanus( "tetanus" );
-const efftype_id effect_under_op( "under_operation" );
 const efftype_id effect_visuals( "visuals" );
 const efftype_id effect_winded( "winded" );
 const efftype_id effect_ridden( "ridden" );
 const efftype_id effect_riding( "riding" );
 const efftype_id effect_has_bag( "has_bag" );
@@ -4272,11 +4271,11 @@ void game::monmove()
     // Now, do active NPCs.
     for( npc &guy : g->all_npcs() ) {
         int turns = 0;
         m.creature_in_field( guy );
         guy.process_turn();
-        while( !guy.is_dead() && ( !guy.in_sleep_state() || guy.has_effect( effect_under_op ) ) &&
+        while( !guy.is_dead() && ( !guy.in_sleep_state() || guy.activity.id() == "ACT_OPERATION" ) &&
                guy.moves > 0 && turns < 10 ) {
             int moves = guy.moves;
             guy.move();
             if( moves == guy.moves ) {
                 // Count every time we exit npc::move() without spending any moves.

```


## base: bd38afd:item.cpp

commit bd38afde275c3d7f44680742fc135ee9ab5fc788 (2016-12-07): Use 'class enum' for the side type
file: src/item.cpp

### The change
```
diff --git a/src/item.cpp b/src/item.cpp
index 35897a7931..6cc41e5d49 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -378,97 +378,99 @@ bool item::covers( const body_part bp ) const
     return get_covered_body_parts().test(bp);
 }
 
 std::bitset<num_bp> item::get_covered_body_parts() const
 {
     return get_covered_body_parts( get_side() );
 }
 
 std::bitset<num_bp> item::get_covered_body_parts( side s ) const
 {
     std::bitset<num_bp> res;
 
     if( is_gun() ) {
         // Currently only used for guns with the should strap mod, other guns might
         // go on another bodypart.
         res.set( bp_torso );
     }
 
     const auto armor = find_armor_data();
     if( armor == nullptr ) {
         return res;
     }
 
     res |= armor->covers;
 
     if( !armor->sided ) {
         return res; // Just ignore the side.
     }
 
     switch( s ) {
-        case BOTH:
+        case side::BOTH:
             break;
 
-        case LEFT:
+        case side::LEFT:
             res.reset(bp_arm_r);
             res.reset(bp_hand_r);
             res.reset(bp_leg_r);
             res.reset(bp_foot_r);
             break;
 
-        case RIGHT:
+        case side::RIGHT:
             res.reset(bp_arm_l);
             res.reset(bp_hand_l);
             res.reset(bp_leg_l);
             res.reset(bp_foot_l);
             break;
     }
 
     return res;
 }
 
 bool item::is_sided() const {
     auto t = find_armor_data();
     return t ? t->sided : false;
 }
 
 side item::get_side() const {
-    return static_cast<side>( get_var( "lateral", BOTH ) );
+    return static_cast<side>( get_var( "lateral", static_cast<int>( side::BOTH ) ) );
 }
 
 bool item::set_side (side s) {
-    if (!is_sided()) return false;
+    if( !is_sided() ) {
+        return false;
+    }
 
-    if (s == BOTH) {
+    if( s == side::BOTH ) {
         erase_var("lateral");
     } else {
-        set_var("lateral", s);
+        set_var("lateral", static_cast<int>( s ) );
     }
 
     return true;
 }
 
 bool item::swap_side()
 {
     return set_side( opposite_side( get_side() ) );
 }
 
 bool item::is_worn_only_with( const item &it ) const
 {
     return is_power_armor() && it.is_power_armor() && it.covers( bp_torso );
 }
 
 item item::in_its_container() const
 {
     return in_container( type->default_container );
 }
 
 item item::in_container( const itype_id &cont ) const
 {
     if( cont != "null" ) {
         item ret( cont, bday );
         ret.contents.push_back( *this );
         if( made_of( LIQUID ) && ret.is_container() ) {
             // Note: we can't use any of the normal normal container functions as they check the
             // container being suitable (seals, watertight etc.)
             ret.contents.back().charges = charges_per_volume( ret.get_container_capacity() );
         }
@@ -2038,93 +2040,93 @@ nc_color item::color_in_inventory() const
             ret = c_ltred;
         }
     } else if (is_book()) {
         if(u->has_identified( typeId() )) {
             auto &tmp = *type->book;
             if( tmp.skill && // Book can improve skill: blue
                 u->get_skill_level( tmp.skill ).can_train() &&
                 u->get_skill_level( tmp.skill ) >= tmp.req &&
                 u->get_skill_level( tmp.skill ) < tmp.level ) {
                 ret = c_ltblue;
             } else if( tmp.skill && // Book can't improve skill right now, but maybe later: pink
                        u->get_skill_level( tmp.skill ).can_train() &&
                        u->get_skill_level( tmp.skill ) < tmp.level ) {
                 ret = c_pink;
             } else if( !u->studied_all_recipes( *type ) ) { // Book can't improve skill anymore, but has more recipes: yellow
                 ret = c_yellow;
             }
         } else {
             ret = c_red; // Book hasn't been identified yet: red
         }
     } else if (is_bionic()) {
         if (!u->has_bionic(typeId())) {
             ret = u->bionic_installation_issues( typeId() ).empty() ? c_green : c_red;
         }
     }
     return ret;
 }
 
 void item::on_wear( Character &p )
 {
-    if (is_sided() && get_side() == BOTH) {
+    if( is_sided() && get_side() == side::BOTH ) {
         // for sided items wear the item on the side which results in least encumbrance
         int lhs = 0, rhs = 0;
 
-        set_side(LEFT);
+        set_side( side::LEFT );
         const auto left_enc = p.get_encumbrance( *this );
         for( size_t i = 0; i < num_bp; i++ ) {
             lhs += left_enc[i].encumbrance;
         }
 
-        set_side(RIGHT);
+        set_side( side::RIGHT );
         const auto right_enc = p.get_encumbrance( *this );
         for( size_t i = 0; i < num_bp; i++ ) {
             rhs += right_enc[i].encumbrance;
         }
 
-        set_side(lhs <= rhs ? LEFT : RIGHT);
+        set_side( lhs <= rhs ? side::LEFT : side::RIGHT );
     }
 
     // TODO: artifacts currently only work with the player character
     if( &p == &g->u && type->artifact ) {
         g->add_artifact_messages( type->artifact->effects_worn );
     }
 
     p.on_item_wear( *this );
 }
 
 void item::on_takeoff( Character &p )
 {
     p.on_item_takeoff( *this );
 
     if (is_sided()) {
-        set_side(BOTH);
+        set_side( side::BOTH );
     }
 }
 
 void item::on_wield( player &p, int mv )
 {
     // TODO: artifacts currently only work with the player character
     if( &p == &g->u && type->artifact ) {
         g->add_artifact_messages( type->artifact->effects_wielded );
     }
 
     if( has_flag("SLOW_WIELD") && !is_gunmod() ) {
         float d = 32.0; // arbitrary linear scaling factor
         if( is_gun() ) {
             d /= std::max( (float)p.get_skill_level( gun_skill() ),  1.0f );
         } else if( is_melee() ) {
             d /= std::max( (float)p.get_skill_level( melee_skill() ), 1.0f );
         }
 
         int penalty = get_var( "volume", type->volume / units::legacy_volume_factor ) * d;
         p.moves -= penalty;
         mv += penalty;
     }
 
     std::string msg;
 
     if( mv > 250 ) {
         msg = _( "It takes you a very long time to wield your %s." );
     } else if( mv > 100 ) {
         msg = _( "It takes you a long time to wield your %s." );
     } else if( mv > 50 ) {
@@ -2343,67 +2345,66 @@ std::string item::tname( unsigned int quantity, bool with_prefix ) const
     if( active && !is_food() && !is_corpse() && ( typeId().length() < 3 || typeId().compare( typeId().length() - 3, 3, "_on" ) != 0 ) ) {
         // Usually the items whose ids end in "_on" have the "active" or "on" string already contained
         // in their name, also food is active while it rots.
         ret << _( " (active)" );
     }
 
     tagtext = ret.str();
 
     ret.str("");
 
     //~ This is a string to construct the item name as it is displayed. This format string has been added for maximum flexibility. The strings are: %1$s: Damage text (eg. "bruised"). %2$s: burn adjectives (eg. "burnt"). %3$s: tool modifier text (eg. "atomic"). %4$s: vehicle part text (eg. "3.8-Liter"). $5$s: main item text (eg. "apple"). %6s: tags (eg. "(wet) (fits)").
     ret << string_format(_("%1$s%2$s%3$s%4$s%5$s%6$s"), damtext.c_str(), burntext.c_str(),
                         modtext.c_str(), vehtext.c_str(), maintext.c_str(), tagtext.c_str());
 
     static const std::string const_str_item_note("item_note");
     if( item_vars.find(const_str_item_note) != item_vars.end() ) {
         //~ %s is an item name. This style is used to denote items with notes.
         return string_format(_("*%s*"), ret.str().c_str());
     } else {
         return ret.str();
     }
 }
 
 std::string item::display_name(unsigned int quantity) const
 {
     std::string name = tname(quantity);
     std::string side;
     std::string qty;
 
     switch (get_side()) {
-        case BOTH:
+        case side::BOTH:
             break;
-
-        case LEFT:
+        case side::LEFT:
             side = string_format(" (%s)", _("left"));
             break;
-        case RIGHT:
+        case side::RIGHT:
             side = string_format(" (%s)", _("right"));
             break;
     }
 
     // @todo Refactor it to eliminate duplication. Handle infinite charges properly in all the cases.
     if( is_container() && contents.size() == 1 && contents.front().charges > 0 ) {
         // a container which is not empty
         qty = string_format(" (%i)", contents.front().charges);
     } else if( is_book() && get_chapters() > 0 ) {
         // a book which has remaining unread chapters
         qty = string_format(" (%i)", get_remaining_chapters(g->u));
     } else if( ammo_capacity() > 0 ) {
         // anything that can be reloaded including tools, magazines, guns and auxiliary gunmods
         qty = string_format(" (%i)", ammo_remaining());
     } else if( is_ammo_container() && !contents.empty() ) {
         qty = string_format( " (%i)", contents.front().charges );
     } else if( count_by_charges() && !has_infinite_charges() ) {
         qty = string_format(" (%i)", charges);
     }
 
     return string_format("%s%s%s", name.c_str(), side.c_str(), qty.c_str());
 }
 
 nc_color item::color() const
 {
     if( is_null() )
         return c_black;
     if( is_corpse() ) {
         return corpse->color;
     }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return get_covered_body_parts( get_side() );
}

std::bitset<num_bp> item::get_covered_body_parts( side s ) const
{
    std::bitset<num_bp> res;

    if( is_gun() ) {
        // Currently only used for guns with the should strap mod, other guns might
        // go on another bodypart.
        res.set( bp_torso );
    }

        return string_format(_("*%s*"), ret.str().c_str());
    } else {
        return ret.str();
    }
}

std::string item::display_name(unsigned int quantity) const
{
    std::string name = tname(quantity);
    std::string side;
    std::string qty;

    switch (get_side()) {
        case side::BOTH:
            break;
        case side::LEFT:
            side = string_format(" (%s)", _("left"));
            break;
        case side::RIGHT:
            side = string_format(" (%s)", _("right"));
            break;
    }

    // @todo Refactor it to eliminate duplication. Handle infinite charges properly in all the cases.
    if( is_container() && contents.size() == 1 && contents.front().charges > 0 ) {
        // a container which is not empty
        qty = string_format(" (%i)", contents.front().charges);
    } else if( is_book() && get_chapters() > 0 ) {
        // a book which has remaining unread chapters
        qty = string_format(" (%i)", get_remaining_chapters(g->u));
    } else if( ammo_capacity() > 0 ) {
        // anything that can be reloaded including tools, magazines, guns and auxiliary gunmods
        qty = string_format(" (%i)", ammo_remaining());
    } else if( is_ammo_container() && !contents.empty() ) {
        qty = string_format( " (%i)", contents.front().charges );
    } else if( count_by_charges() && !has_infinite_charges() ) {
        qty = string_format(" (%i)", charges);
    }

    return string_format("%s%s%s", name.c_str(), side.c_str(), qty.c_str());
}

nc_color item::color() const
{
    if( is_null() )
        return c_black;
    if( is_corpse() ) {
        return corpse->color;
    }
    return type->color;
}

int item::price( bool practical ) const
{
    int res = 0;

    visit_items( [&res, practical]( const item *e ) {
        if( e->rotten() ) {
            // @todo Special case things that stay useful when rotten
            return VisitResponse::NEXT;
        }

```

### The later fix (d2f3da4b21c2f6fbce8e2646459c087b7f2b13ed, 32 days later): Fix MSVC build error (#19913)
```
d2f3da4b21c2f6fbce8e2646459c087b7f2b13ed
2017-01-08
Fix MSVC build error (#19913)

* Explicitly cast double to int then cast int to enum
* Write a line of comment


diff --git a/src/item.cpp b/src/item.cpp
index 8ed677f77e..9033985ca4 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -429,11 +429,12 @@ bool item::is_sided() const {
     auto t = find_armor_data();
     return t ? t->sided : false;
 }
 
 side item::get_side() const {
-    return static_cast<side>( get_var( "lateral", static_cast<int>( side::BOTH ) ) );
+    // MSVC complains if directly cast double to enum
+    return static_cast<side>( static_cast<int>( get_var( "lateral", static_cast<int>( side::BOTH ) ) ) );
 }
 
 bool item::set_side (side s) {
     if( !is_sided() ) {
         return false;

```


## base: 528711f:veh_interact.cpp

commit 528711fffc6f5ec43419e93399fc3fad27c91238 (2020-06-17): Update map cache after install & remove
file: src/veh_interact.cpp

### The change
```
diff --git a/src/veh_interact.cpp b/src/veh_interact.cpp
index cbe0c51d5b..00ed4e3a35 100644
--- a/src/veh_interact.cpp
+++ b/src/veh_interact.cpp
@@ -3011,61 +3011,61 @@ void veh_interact::complete_vehicle( player &p )
 
                 // Restore previous view offsets.
                 p.view_offset = old_view_offset;
 
                 int dir = static_cast<int>( atan2( static_cast<float>( delta.y ),
                                                    static_cast<float>( delta.x ) ) * 180.0 / M_PI );
                 dir -= veh->face.dir();
                 while( dir < 0 ) {
                     dir += 360;
                 }
                 while( dir > 360 ) {
                     dir -= 360;
                 }
 
                 veh->parts[partnum].direction = dir;
             }
 
             const tripoint vehp = veh->global_pos3() + tripoint( q, 0 );
             // TODO: allow boarding for non-players as well.
             player *const pl = g->critter_at<player>( vehp );
             if( vpinfo.has_flag( VPFLAG_BOARDABLE ) && pl ) {
                 g->m.board_vehicle( vehp, pl );
             }
 
             p.add_msg_if_player( m_good, _( "You install a %1$s into the %2$s." ), veh->parts[ partnum ].name(),
                                  veh->name );
 
             for( const auto &sk : vpinfo.install_skills ) {
                 p.practice( sk.first, veh_utils::calc_xp_gain( vpinfo, sk.first, p ) );
             }
-
+            g->m.update_vehicle_cache( veh, veh->sm_pos.z );
             break;
         }
 
         case 'r': {
             veh_utils::repair_part( *veh, veh->parts[ vehicle_part ], p );
             break;
         }
 
         case 'f': {
             if( p.activity.targets.empty() || !p.activity.targets.front() ) {
                 debugmsg( "Activity ACT_VEHICLE: missing refill source" );
                 break;
             }
 
             item_location &src = p.activity.targets.front();
             struct vehicle_part &pt = veh->parts[ vehicle_part ];
             if( pt.is_tank() && src->is_container() && !src->contents.empty() ) {
                 item &contained = src->contents.legacy_front();
                 contained.charges -= pt.base.fill_with( *contained.type, contained.charges );
                 src->on_contents_changed();
 
                 if( pt.remaining_ammo_capacity() ) {
                     //~ 1$s vehicle name, 2$s tank name
                     p.add_msg_if_player( m_good, _( "You refill the %1$s's %2$s." ), veh->name, pt.name() );
                 } else {
                     //~ 1$s vehicle name, 2$s tank name
                     p.add_msg_if_player( m_good, _( "You completely refill the %1$s's %2$s." ), veh->name, pt.name() );
                 }
 
                 if( src->contents.legacy_front().charges == 0 ) {
@@ -3159,35 +3159,36 @@ void veh_interact::complete_vehicle( player &p )
                 if( smash_remove ) {
                     item_group::ItemList pieces = veh->parts[vehicle_part].pieces_for_broken_part();
                     resulting_items.insert( resulting_items.end(), pieces.begin(), pieces.end() );
                 } else {
                     resulting_items.push_back( veh->parts[vehicle_part].properties_to_item() );
                 }
                 for( const std::pair<const skill_id, int> &sk : vpinfo.install_skills ) {
                     // removal is half as educational as installation
                     p.practice( sk.first, veh_utils::calc_xp_gain( vpinfo, sk.first, p ) / 2 );
                 }
             }
 
             if( veh->parts.size() < 2 ) {
                 p.add_msg_if_player( _( "You completely dismantle the %s." ), veh->name );
                 p.activity.set_to_null();
                 g->m.destroy_vehicle( veh );
             } else {
                 veh->remove_part( vehicle_part );
                 veh->part_removal_cleanup();
             }
             // This will be part of an NPC "job" where they need to clean up the acitivty items afterwards
             if( p.is_npc() ) {
                 for( item &it : resulting_items ) {
                     it.set_var( "activity_var", p.name );
                 }
             }
             // Finally, put all the reults somewhere (we wanted to wait until this
             // point because we don't want to put them back into the vehicle part
             // that just got removed).
             put_into_vehicle_or_drop( p, item_drop_reason::deliberate, resulting_items );
+            g->m.update_vehicle_cache( veh, veh->sm_pos.z );
             break;
         }
     }
     p.invalidate_crafting_inventory();
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    point d( p.activity.values[4], p.activity.values[5] );
    int vehicle_part = p.activity.values[6];
    const vpart_id part_id( p.activity.str_values[0] );

    const vpart_info &vpinfo = part_id.obj();

    // cmd = Install Repair reFill remOve Siphon Unload reName relAbel
    switch( static_cast<char>( p.activity.index ) ) {
        case 'i': {
            const inventory &inv = p.crafting_inventory();

            const auto reqs = vpinfo.install_requirements();
            if( !reqs.can_make_with_inventory( inv, is_crafting_component ) ) {
                add_msg( m_info, _( "You don't meet the requirements to install the %s." ), vpinfo.name() );
                break;
            }

            // consume items extracting a match for the parts base item
            item base;
            for( const auto &e : reqs.get_components() ) {
                for( auto &obj : p.consume_items( e, 1, is_crafting_component ) ) {
                    if( obj.typeId() == vpinfo.item ) {
                        base = obj;
                    }
                }
            }
            if( base.is_null() ) {
                if( !p.has_trait( trait_DEBUG_HS ) ) {
                    add_msg( m_info, _( "Could not find base part in requirements for %s." ), vpinfo.name() );
                    break;
                } else {
                    base = item( vpinfo.item );
                }
            }

            for( const auto &e : reqs.get_tools() ) {
                p.consume_tools( e );
            }

            p.invalidate_crafting_inventory();

            int partnum = !base.is_null() ? veh->install_part( d, part_id,
                          std::move( base ) ) : -1;
            if( partnum < 0 ) {
                debugmsg( "complete_vehicle install part fails dx=%d dy=%d id=%s", d.x, d.y, part_id.c_str() );
                break;
            }

            // Need map-relative coordinates to compare to output of look_around.
            // Need to call coord_translate() directly since it's a new part.
            const point q = veh->coord_translate( d );

            if( vpinfo.has_flag( VPFLAG_CONE_LIGHT ) ||
                vpinfo.has_flag( VPFLAG_WIDE_CONE_LIGHT ) ||
                vpinfo.has_flag( VPFLAG_HALF_CIRCLE_LIGHT ) ) {
                // Stash offset and set it to the location of the part so look_around will start there.
                const tripoint old_view_offset = p.view_offset;
                const tripoint offset = veh->global_pos3() + q;
                p.view_offset = offset - p.pos();

                point delta;
                do {
                    popup( _( "Press space, choose a facing direction for the new %s and confirm with enter." ),
                           vpinfo.name() );
                    const cata::optional<tripoint> chosen = g->look_around();
                    if( !chosen ) {
                        continue;
                    }
                    delta = ( *chosen - offset ).xy();
                    // atan2 only gives reasonable values when delta is not all zero
                } while( delta == point_zero );

                // Restore previous view offsets.
                p.view_offset = old_view_offset;

                int dir = static_cast<int>( atan2( static_cast<float>( delta.y ),
                                                   static_cast<float>( delta.x ) ) * 180.0 / M_PI );
                dir -= veh->face.dir();
                while( dir < 0 ) {
                    dir += 360;
                }
                while( dir > 360 ) {
                    dir -= 360;
                }

                veh->parts[partnum].direction = dir;
            }

            const tripoint vehp = veh->global_pos3() + tripoint( q, 0 );
            // TODO: allow boarding for non-players as well.
            player *const pl = g->critter_at<player>( vehp );
            if( vpinfo.has_flag( VPFLAG_BOARDABLE ) && pl ) {
                g->m.board_vehicle( vehp, pl );
            }

            p.add_msg_if_player( m_good, _( "You install a %1$s into the %2$s." ), veh->parts[ partnum ].name(),
                                 veh->name );

            for( const auto &sk : vpinfo.install_skills ) {
                p.practice( sk.first, veh_utils::calc_xp_gain( vpinfo, sk.first, p ) );
            }
            g->m.update_vehicle_cache( veh, veh->sm_pos.z );
            break;
        }

        case 'r': {
            veh_utils::repair_part( *veh, veh->parts[ vehicle_part ], p );
            break;
        }

        case 'f': {
            if( p.activity.targets.empty() || !p.activity.targets.front() ) {
                debugmsg( "Activity ACT_VEHICLE: missing refill source" );
                break;
            }

            item_location &src = p.activity.targets.front();
            struct vehicle_part &pt = veh->parts[ vehicle_part ];
            if( pt.is_tank() && src->is_container() && !src->contents.empty() ) {
                item &contained = src->contents.legacy_front();
                contained.charges -= pt.base.fill_with( *contained.type, contained.charges );
                src->on_contents_changed();

                if( pt.remaining_ammo_capacity() ) {
                    //~ 1$s vehicle name, 2$s tank name
                    p.add_msg_if_player( m_good, _( "You refill the %1$s's %2$s." ), veh->name, pt.name() );
                } else {
                    //~ 1$s vehicle name, 2$s tank name
                    p.add_msg_if_player( m_good, _( "You completely refill the %1$s's %2$s." ), veh->name, pt.name() );
                }

                if( src->contents.legacy_front().charges == 0 ) {
                    src->remove_item( src->contents.legacy_front() );
                } else {
                    p.add_msg_if_player( m_good, _( "There's some left over!" ) );
                }

            } else if( pt.is_fuel_store() ) {
                auto qty = src->charges;
                pt.base.reload( p, std::move( src ), qty );

                //~ 1$s vehicle name, 2$s reactor name
                p.add_msg_if_player( m_good, _( "You refuel the %1$s's %2$s." ), veh->name, pt.name() );

            } else {
                debugmsg( "vehicle part is not reloadable" );
                break;
            }

            veh->invalidate_mass();
            break;
        }

        case 'o': {
            const inventory &inv = p.crafting_inventory();
            if( vehicle_part >= static_cast<int>( veh->parts.size() ) ) {
                vehicle_part = veh->get_next_shifted_index( vehicle_part, p );
                if( vehicle_part == -1 ) {
                    p.add_msg_if_player( m_info, _( "The %s has already been removed by someone else." ),
                                         vpinfo.name() );
                    return;
                }
            }
            const auto reqs = vpinfo.removal_requirements();
            if( !reqs.can_make_with_inventory( inv, is_crafting_component ) ) {
                add_msg( m_info, _( "You don't meet the requirements to remove the %s." ), vpinfo.name() );
                break;
            }

            for( const auto &e : reqs.get_components() ) {
                p.consume_items( e, 1, is_crafting_component );
            }
            for( const auto &e : reqs.get_tools() ) {
                p.consume_tools( e );
            }

            p.invalidate_crafting_inventory();

            // This will be a list of all the items which arise from this removal.
            std::list<item> resulting_items;

            // First we get all the contents of the part
            vehicle_stack contents = veh->get_items( vehicle_part );
            resulting_items.insert( resulting_items.end(), contents.begin(), contents.end() );
            contents.clear();

            // Power cables must remove parts from the target vehicle, too.
            if( veh->part_flag( vehicle_part, "POWER_TRANSFER" ) ) {
                veh->remove_remote_part( vehicle_part );
            }
            if( veh->is_towing() || veh->is_towed() ) {
                std::cout << "vehicle is towing/towed" << std::endl;
                vehicle *other_veh = veh->is_towing() ? veh->tow_data.get_towed() : veh->tow_data.get_towed_by();
                if( other_veh ) {
                    std::cout << "other veh exists" << std::endl;
                    other_veh->remove_part( other_veh->part_with_feature( other_veh->get_tow_part(), "TOW_CABLE",
                                            true ) );
                    other_veh->tow_data.clear_towing();
                }
                veh->tow_data.clear_towing();
            }
            bool broken = veh->parts[ vehicle_part ].is_broken();
            bool smash_remove = veh->parts[vehicle_part].info().has_flag( "SMASH_REMOVE" );

            if( broken ) {
                p.add_msg_if_player( _( "You remove the broken %1$s from the %2$s." ),
                                     veh->parts[ vehicle_part ].name(), veh->name );
            } else if( smash_remove ) {
                p.add_msg_if_player( _( "You smash the %1$s to bits, removing it from the %2$s." ),
                                     veh->parts[ vehicle_part ].name(), veh->name );
            } else {
                p.add_msg_if_player( _( "You remove the %1$s from the %2$s." ),
                                     veh->parts[ vehicle_part ].name(), veh->name );
            }

            if( broken ) {
                item_group::ItemList pieces = veh->parts[vehicle_part].pieces_for_broken_part();
                resulting_items.insert( resulting_items.end(), pieces.begin(), pieces.end() );
            } else {
                if( smash_remove ) {
                    item_group::ItemList pieces = veh->parts[vehicle_part].pieces_for_broken_part();
                    resulting_items.insert( resulting_items.end(), pieces.begin(), pieces.end() );
                } else {
                    resulting_items.push_back( veh->parts[vehicle_part].properties_to_item() );
                }
                for( const std::pair<const skill_id, int> &sk : vpinfo.install_skills ) {
                    // removal is half as educational as installation
                    p.practice( sk.first, veh_utils::calc_xp_gain( vpinfo, sk.first, p ) / 2 );
                }
            }

            if( veh->parts.size() < 2 ) {
                p.add_msg_if_player( _( "You completely dismantle the %s." ), veh->name );
                p.activity.set_to_null();
                g->m.destroy_vehicle( veh );
            } else {
                veh->remove_part( vehicle_part );
                veh->part_removal_cleanup();
            }
            // This will be part of an NPC "job" where they need to clean up the acitivty items afterwards
            if( p.is_npc() ) {
                for( item &it : resulting_items ) {
                    it.set_var( "activity_var", p.name );
                }
            }
            // Finally, put all the reults somewhere (we wanted to wait until this
            // point because we don't want to put them back into the vehicle part
            // that just got removed).
            put_into_vehicle_or_drop( p, item_drop_reason::deliberate, resulting_items );
            g->m.update_vehicle_cache( veh, veh->sm_pos.z );
            break;
        }
    }

```

### The later fix (5699db334d2e737285a74b7467726b208f0676d2, 12 days later): Fix Segmentation Fault When Removing Last Part Of Vehicle (#41660)
```
5699db334d2e737285a74b7467726b208f0676d2
2020-06-29
Fix Segmentation Fault When Removing Last Part Of Vehicle (#41660)



diff --git a/src/veh_interact.cpp b/src/veh_interact.cpp
index 4b2436563f..051bb37277 100644
--- a/src/veh_interact.cpp
+++ b/src/veh_interact.cpp
@@ -3183,10 +3183,11 @@ void veh_interact::complete_vehicle( player &p )
                 p.activity.set_to_null();
                 g->m.destroy_vehicle( veh );
             } else {
                 veh->remove_part( vehicle_part );
                 veh->part_removal_cleanup();
+                g->m.update_vehicle_cache( veh, veh->sm_pos.z );
             }
             // This will be part of an NPC "job" where they need to clean up the acitivty items afterwards
             if( p.is_npc() ) {
                 for( item &it : resulting_items ) {
                     it.set_var( "activity_var", p.name );
@@ -3194,11 +3195,10 @@ void veh_interact::complete_vehicle( player &p )
             }
             // Finally, put all the reults somewhere (we wanted to wait until this
             // point because we don't want to put them back into the vehicle part
             // that just got removed).
             put_into_vehicle_or_drop( p, item_drop_reason::deliberate, resulting_items );
-            g->m.update_vehicle_cache( veh, veh->sm_pos.z );
             break;
         }
     }
     p.invalidate_crafting_inventory();
 }

```


## base: b08469d:vehicle.cpp

commit b08469d2e682f00351444e90827aee17b5dd0e7c (2015-08-13): fixed up the code to look better and made the vehicle_scoop part mount underneath the vehicle, causing landmines to explode
file: src/vehicle.cpp

### The change
```
diff --git a/src/vehicle.cpp b/src/vehicle.cpp
index 530519e281..2a59034da3 100644
--- a/src/vehicle.cpp
+++ b/src/vehicle.cpp
@@ -1,59 +1,59 @@
 #include "vehicle.h"
 #include "map.h"
 #include "mapbuffer.h"
 #include "output.h"
 #include "game.h"
 #include "map.h"
 #include "item.h"
 #include "item_group.h"
 #include "veh_interact.h"
 #include "cursesdef.h"
 #include "catacharset.h"
 #include "overmapbuffer.h"
 #include "messages.h"
 #include "ui.h"
 #include "debug.h"
 #include "sounds.h"
 #include "translations.h"
 #include "options.h"
 #include "material.h"
 #include "monster.h"
 #include "npc.h"
 #include "veh_type.h"
 #include "trap.h"
 #include "itype.h"
 #include "submap.h"
 #include "mapdata.h"
 #include "mtype.h"
 #include "weather.h"
-
+#include "map_iterator.h"
 #include <fstream>
 #include <sstream>
 #include <stdlib.h>
 #include <set>
 #include <queue>
 #include <math.h>
 #include <array>
 
 /*
  * Speed up all those if ( blarg == "structure" ) statements that are used everywhere;
  *   assemble "structure" once here instead of repeatedly later.
  */
 static const itype_id fuel_type_gasoline("gasoline");
 static const itype_id fuel_type_diesel("diesel");
 static const itype_id fuel_type_battery("battery");
 static const itype_id fuel_type_plutonium("plut_cell");
 static const itype_id fuel_type_plasma("plasma");
 static const itype_id fuel_type_water("water_clean");
 static const itype_id fuel_type_muscle("muscle");
 static const std::string part_location_structure("structure");
 
 const std::array<fuel_type, 7> &get_fuel_types()
 {
 
     static const std::array<fuel_type, 7> fuel_types = {{
         fuel_type {fuel_type_gasoline,  c_ltred,   100, 1},
         fuel_type {fuel_type_diesel,    c_brown,   100, 1},
         fuel_type {fuel_type_battery,   c_yellow,  1,   1},
         fuel_type {fuel_type_plutonium, c_ltgreen, 1,   1000},
         fuel_type {fuel_type_plasma,    c_ltblue,  100, 100},
@@ -3743,102 +3743,100 @@ void vehicle::idle(bool on_map) {
     } else {
         if( engine_on && g->u.sees( global_pos3() ) &&
             has_engine_type_not(fuel_type_muscle, true) ) {
             add_msg(_("The %s's engine dies!"), name.c_str());
         }
         engine_on = false;
     }
 
     if (stereo_on) {
         play_music();
     }
 
     if (chimes_on) {
         play_chimes();
     }
 
     if (on_map && is_alarm_on) {
         alarm();
     }
 
     if( on_map ) {
         update_time();
         if(scoop_on){
             operate_scoop();
         }
     }
 }
 void vehicle::operate_scoop()
 {
     std::vector<int> scoops = all_parts_with_feature( "SCOOP" );
-    auto veh_points = get_points();
     for( int scoop : scoops ) {
         const int chance_to_damage_item = 9;
         int max_pickup_size = parts[scoop].info().size/10;
         const char *sound_msgs[] = {_("Whirrrr"), _("Ker-chunk"), _("Swish"), _("Cugugugugug")};
         sounds::sound( global_pos3() + parts[scoop].precalc[0], rng( 20, 35 ), sound_msgs[rng( 0, 3 )] );
-        std::vector<tripoint> part_points;
-        for(int x = -1;x <= 1;x++){
-            for(int y = -1; y <= 1; y++){
-                tripoint current(x,y,global_pos3().z);
-                part_points.push_back(current);
-            }
+        std::vector<tripoint> parts_points;
+        for(const tripoint &current = g->m.points_in_radius(global_pos3() + parts[scoop].precalc[0],1)){
+            parts_points.push_back(current);
         }
-        for( const tripoint &position : part_points ) {
+        for( const tripoint &position : parts_points ) {
             g->m.mop_spills( position );
-            if( g->m.has_items( position ) ) {
-                item* that_item_there = NULL;
-                const map_stack q = g->m.i_at( position );
-                size_t itemdex = 0;
-                for( auto it : q ) {
-                    if( it.volume() < max_pickup_size ) {
-                        that_item_there = g->m.item_from( position, itemdex );
-                        break;
-                    }
-                    itemdex++;
-                }
-                if(!that_item_there){
-                    continue;
-                }
-                if( one_in( chance_to_damage_item ) &&
-                   that_item_there->damage < 4){//The scoop will not destroy the item, but it may damage it a bit.
-                        that_item_there->damage += 1;
-                        sounds::sound( position, 50, _("BEEEThump") );//The scoop gets a lot louder when breaking an item.
-                }
-                const int battery_deficit = discharge_battery( that_item_there->weight() * scoop_epower / rng( 8, 15 ) );
-                if( battery_deficit == 0
-                        && add_item( scoop, *that_item_there ) ) {
-                    g->m.i_rem( position, itemdex );
-                } else {
-                    break;//otherwise move on to the next scoop.
+            if(! g->m.has_items( position ) ) {
+                continue;
+            }
+            item* that_item_there = NULL;
+            const map_stack q = g->m.i_at( position );
+            size_t itemdex = 0;
+            for( auto it : q ) {
+                if( it.volume() < max_pickup_size ) {
+                    that_item_there = g->m.item_from( position, itemdex );
+                    break;
                 }
+                itemdex++;
+            }
+            if(!that_item_there){
+                continue;
             }
+            if( one_in( chance_to_damage_item ) &&
+               that_item_there->damage < 4){//The scoop will not destroy the item, but it may damage it a bit.
+                    that_item_there->damage += 1;
+                    sounds::sound( position, 50, _("BEEEThump") );//The scoop gets a lot louder when breaking an item.
+            }
+            const int battery_deficit = discharge_battery( that_item_there->weight() * scoop_epower / rng( 8, 15 ) );
+            if( battery_deficit == 0
+                    && add_item( scoop, *that_item_there ) ) {
+                g->m.i_rem( position, itemdex );
+            } else {
+                break;//otherwise move on to the next scoop.
+            }
+
         }
     }
 }
 void vehicle::alarm(){
     if (one_in(4)) {
         //first check if the alarm is still installed
         bool found_alarm = has_security_working();
 
         //if alarm found, make noise, else set alarm disabled
         if (found_alarm){
             const char *sound_msgs[] = { _("WHOOP WHOOP"), _("NEEeu NEEeu NEEeu"), _("BLEEEEEEP"), _("WREEP")};
             sounds::sound( global_pos3(), (int) rng(45,80), sound_msgs[rng(0,3)]);
             if (one_in(1000)) is_alarm_on = false;
         } else{
             is_alarm_on = false;
         }
     }
 }
 
 void vehicle::slow_leak()
 {
     //for each of your badly damaged tanks (lower than 50% health), leak a small amount of liquid
     // damaged batteries self-discharge without leaking
     for( auto &elem : fuel ) {
         vehicle_part &part = parts[elem];
         vpart_info pinfo = part_info( elem );
         if( pinfo.fuel_type != fuel_type_gasoline && pinfo.fuel_type != fuel_type_diesel &&
             pinfo.fuel_type != fuel_type_battery && pinfo.fuel_type != fuel_type_water ) {
             // Not a liquid fuel or battery
             continue;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

                    && add_item( scoop, *that_item_there ) ) {
                g->m.i_rem( position, itemdex );
            } else {
                break;//otherwise move on to the next scoop.
            }

```

### The later fix (c70d354564d41a3b2fb05b146912dcd513accd24, 0 days later): fixed compilation error
```
c70d354564d41a3b2fb05b146912dcd513accd24
2015-08-13
fixed compilation error



diff --git a/src/vehicle.cpp b/src/vehicle.cpp
index 2a59034da3..8f799d11bd 100644
--- a/src/vehicle.cpp
+++ b/src/vehicle.cpp
@@ -3774,11 +3774,11 @@ void vehicle::operate_scoop()
         const int chance_to_damage_item = 9;
         int max_pickup_size = parts[scoop].info().size/10;
         const char *sound_msgs[] = {_("Whirrrr"), _("Ker-chunk"), _("Swish"), _("Cugugugugug")};
         sounds::sound( global_pos3() + parts[scoop].precalc[0], rng( 20, 35 ), sound_msgs[rng( 0, 3 )] );
         std::vector<tripoint> parts_points;
-        for(const tripoint &current = g->m.points_in_radius(global_pos3() + parts[scoop].precalc[0],1)){
+        for(const tripoint &current : g->m.points_in_radius(global_pos3() + parts[scoop].precalc[0],1)){
             parts_points.push_back(current);
         }
         for( const tripoint &position : parts_points ) {
             g->m.mop_spills( position );
             if(! g->m.has_items( position ) ) {
@@ -3798,11 +3798,11 @@ void vehicle::operate_scoop()
                 continue;
             }
             if( one_in( chance_to_damage_item ) &&
                that_item_there->damage < 4){//The scoop will not destroy the item, but it may damage it a bit.
                     that_item_there->damage += 1;
-                    sounds::sound( position, 50, _("BEEEThump") );//The scoop gets a lot louder when breaking an item.
+                    sounds::sound( position, rng(10,that_item_there->volume() * 2 + 10, _("BEEEThump") );//The scoop gets a lot louder when breaking an item.
             }
             const int battery_deficit = discharge_battery( that_item_there->weight() * scoop_epower / rng( 8, 15 ) );
             if( battery_deficit == 0
                     && add_item( scoop, *that_item_there ) ) {
                 g->m.i_rem( position, itemdex );

```


## base: 208e0e8:veh_type.h

commit 208e0e8f522bf6b260fdc80dfbc6a7ffc85f89c2 (2013-09-16): New vehicle part: reinforced glass.
file: veh_type.h

### The change
```
diff --git a/veh_type.h b/veh_type.h
index 855883751c..610fe71a70 100644
--- a/veh_type.h
+++ b/veh_type.h
@@ -17,60 +17,61 @@ enum vpart_id
 
 // external parts
     vp_seat,
     vp_saddle,
     vp_bed,
     vp_frame_h,
     vp_frame_v,
     vp_frame_c,
     vp_frame_y,
     vp_frame_u,
     vp_frame_n,
     vp_frame_b,
     vp_frame_h2,
     vp_frame_v2,
     vp_frame_cover,
     vp_frame_handle,
     vp_board_h,
     vp_board_v,
     vp_board_y,
     vp_board_u,
     vp_board_n,
     vp_board_b,
     vp_aisle_h2,
     vp_aisle_v2,
     vp_floor_trunk,
     vp_roof,
     vp_door,
     vp_door_o,
     vp_door_i,
     vp_window,
+    vp_reinforced_window,
     vp_blade_h,
     vp_blade_v,
     vp_spike_h,
     vp_spike_v = vp_spike_h,
 
     vp_wheel,
     vp_wheel_wide,
     vp_wheel_wide_under,
     vp_wheel_bicycle,
     vp_wheel_motorbike,
     vp_wheel_small,
     vp_wheel_caster,
 
     vp_engine_gas_1cyl,
     vp_engine_gas_v2,
     vp_engine_gas_i4,
     vp_engine_gas_v6,
     vp_engine_gas_v8,
     vp_engine_motor,
     vp_engine_motor_large,
     vp_engine_plasma,
     vp_engine_foot_crank,
     vp_fuel_tank_gas,
     vp_fuel_tank_batt,
     vp_fuel_tank_plut,
     vp_fuel_tank_hydrogen,
     vp_fuel_tank_water,
     vp_cargo_trunk, // over
     vp_cargo_box,   // over
 

```

### The later fix (807437c152fa84766f2588983646abe21037b854, 1 days later): Fix mass vpart enum shift from reenforced windshield
```
807437c152fa84766f2588983646abe21037b854
2013-09-17
Fix mass vpart enum shift from reenforced windshield



diff --git a/veh_type.h b/veh_type.h
index 610fe71a70..73cb263cbf 100644
--- a/veh_type.h
+++ b/veh_type.h
@@ -42,11 +42,10 @@ enum vpart_id
     vp_roof,
     vp_door,
     vp_door_o,
     vp_door_i,
     vp_window,
-    vp_reinforced_window,
     vp_blade_h,
     vp_blade_v,
     vp_spike_h,
     vp_spike_v = vp_spike_h,
 
@@ -93,10 +92,12 @@ enum vpart_id
     vp_superalloy_plate,
     vp_spiked_plate,
     vp_hard_plate,
 
     vp_head_light,
+// added after 0.8
+    vp_reinforced_window,
 
     num_vparts
 };
 
 /* Flag info:

```


## base: ab0e62c:item.cpp

commit ab0e62c9cfe530f8ee34dee200d29b9bf7fe4058 (2023-08-04): fix another issue with bp fouling
file: src/item.cpp

### The change
```
diff --git a/src/item.cpp b/src/item.cpp
index fdce405f08..d0cba53f30 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -13410,65 +13410,65 @@ bool item::process_tool( Character *carrier, const tripoint &pos )
             return true;
         }
     }
 
     int energy = 0;
     if( type->tool->turns_per_charge > 0 &&
         to_turn<int>( calendar::turn ) % type->tool->turns_per_charge == 0 ) {
         energy = std::max( ammo_required(), 1 );
     } else if( type->tool->power_draw > 0_W ) {
         // kJ (battery unit) per second
         energy = units::to_kilowatt( type->tool->power_draw );
         // energy_bat remainder results in chance at additional charge/discharge
         const int kw_in_mw = units::to_milliwatt( 1_kW );
         energy += x_in_y( units::to_milliwatt( type->tool->power_draw ) % kw_in_mw, kw_in_mw ) ? 1 : 0;
     }
 
     if( energy > 0 ) {
         ammo_consume( energy, pos, carrier );
     }
 
     type->tick( carrier, *this, pos );
     return false;
 }
 
 bool item::process_blackpowder_fouling( Character *carrier )
 {
     // rust is deterministic. 12 hours for first rust, then 24 (36 total), then 36 (72 total) and finally 48 (120 hours to go to XX)
     // this speeds up by the amount the gun is dirty, 2-6x as fast depending on dirt level.
     set_var( "rust_timer", get_var( "rust_timer", 0 ) + 1 + static_cast<int>( get_var( "dirt",
              0 ) / 2000 ) );
-    if( damage() < max_damage() && get_var( "rust_timer", 0 ) > 43200.0 / ( damage() + 1 ) ) {
+    if( damage() < max_damage() && get_var( "rust_timer", 0 ) > 43200.0 * ( damage() + 1 ) ) {
         inc_damage();
         set_var( "rust_timer", 0 );
         if( carrier ) {
-            carrier->add_msg_if_player( m_bad, _( "Your %s rusts due to blackpowder fouling." ), tname() );
+            carrier->add_msg_if_player( m_bad, _( "Your %s rusts due to corrosive powder fouling." ), tname() );
         }
     }
     return false;
 }
 
 bool item::process( map &here, Character *carrier, const tripoint &pos, float insulation,
                     temperature_flag flag, float spoil_multiplier_parent, bool recursive )
 {
     process_relic( carrier, pos );
     if( recursive ) {
         contents.process( here, carrier, pos, type->insulation_factor * insulation, flag,
                           spoil_multiplier_parent );
     }
     return process_internal( here, carrier, pos, insulation, flag, spoil_multiplier_parent );
 }
 
 bool item::leak( map &here, Character *carrier, const tripoint &pos, item_pocket *pocke )
 {
     if( is_container() ) {
         contents.leak( here, carrier, pos, pocke );
         return false;
     } else if( this->made_of( phase_id::LIQUID ) && !this->is_frozen_liquid() ) {
         if( pocke ) {
             if( pocke->watertight() ) {
                 unset_flag( flag_FROM_FROZEN_LIQUID );
                 return false;
             }
             return true;
         }
         return true;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return has_flag( flag_NO_DROP );
}

bool item::process_linked_item( Character *carrier, const tripoint & /*pos*/,
                                const link_state required_state )
{
    if( carrier == nullptr ) {
        erase_var( "cable" );
        active = false;
        return false;
    }

```

### The later fix (cdd0e43116406740dff68941af64c9441f4c6500, 1 days later): fix it to work actually
```
cdd0e43116406740dff68941af64c9441f4c6500
2023-08-05
fix it to work actually



diff --git a/src/item.cpp b/src/item.cpp
index d0cba53f30..3f5ffd0e74 100644
--- a/src/item.cpp
+++ b/src/item.cpp
@@ -13433,13 +13433,13 @@ bool item::process_tool( Character *carrier, const tripoint &pos )
 
 bool item::process_blackpowder_fouling( Character *carrier )
 {
     // rust is deterministic. 12 hours for first rust, then 24 (36 total), then 36 (72 total) and finally 48 (120 hours to go to XX)
     // this speeds up by the amount the gun is dirty, 2-6x as fast depending on dirt level.
-    set_var( "rust_timer", get_var( "rust_timer", 0 ) + 1 + static_cast<int>( get_var( "dirt",
-             0 ) / 2000 ) );
-    if( damage() < max_damage() && get_var( "rust_timer", 0 ) > 43200.0 * ( damage() + 1 ) ) {
+    set_var( "rust_timer", get_var( "rust_timer", 0 ) + 1 + get_var( "dirt", 0 ) / 2000 );
+	double time_mult = 1.0 + ( 4.0 * static_cast<double>( damage() ) ) / static_cast<double>( max_damage() );
+    if( damage() < max_damage() && get_var( "rust_timer", 0 ) > 43200.0 * time_mult ) {
         inc_damage();
         set_var( "rust_timer", 0 );
         if( carrier ) {
             carrier->add_msg_if_player( m_bad, _( "Your %s rusts due to corrosive powder fouling." ), tname() );
         }

```


## base: ea574d6:activity_actor.cpp

commit ea574d6451872cda099f61abcabf11834b4cd9de (2024-01-16): Fix segfault when using vehicle tool to hacksaw (#70945)
file: src/activity_actor.cpp

### The change
```
diff --git a/src/activity_actor.cpp b/src/activity_actor.cpp
index f32046cf28..472e34fa11 100644
--- a/src/activity_actor.cpp
+++ b/src/activity_actor.cpp
@@ -1217,103 +1217,143 @@ void hacksaw_activity_actor::start( player_activity &act, Character &/*who*/ )
 
     if( here.has_furn( target ) ) {
         const furn_id furn_type = here.furn( target );
         if( !furn_type->hacksaw->valid() ) {
             if( !testing ) {
                 debugmsg( "%s hacksaw is invalid", furn_type.id().str() );
             }
             act.set_to_null();
             return;
         }
 
         moves_before_quality = to_moves<int>( furn_type->hacksaw->duration() );
     } else if( !here.ter( target )->is_null() ) {
         const ter_id ter_type = here.ter( target );
         if( !ter_type->hacksaw->valid() ) {
             if( !testing ) {
                 debugmsg( "%s hacksaw is invalid", ter_type.id().str() );
             }
             act.set_to_null();
             return;
         }
         moves_before_quality = to_moves<int>( ter_type->hacksaw->duration() );
     } else {
         if( !testing ) {
             debugmsg( "hacksaw activity called on invalid terrain" );
         }
         act.set_to_null();
         return;
     }
 
-    const int qual = tool->get_quality( qual_SAW_M );
+    int qual;
+    if( type.has_value() ) {
+        item veh_tool = item( type.value(), calendar::turn );
+        for( const std::pair<const quality_id, int> &quality : type.value()->qualities ) {
+            if( quality.first == qual_SAW_M ) {
+                qual = quality.second;
+            }
+        }
+        for( const std::pair<const quality_id, int> &quality : type.value()->charged_qualities ) {
+            if( quality.first == qual_SAW_M ) {
+                qual = std::max( qual, quality.second );
+            }
+        }
+    } else {
+        qual = tool->get_quality( qual_SAW_M );
+    }
     if( qual < 2 ) {
         if( !testing ) {
             debugmsg( "Item %s with 'HACKSAW' use action requires SAW_M quality of at least 2.",
                       tool->typeId().c_str() );
         }
         act.set_to_null();
         return;
     }
 
     //Speed of hacksaw action is the SAW_M quality over 2, 2 being the hacksaw level.
     //3 makes the speed one-and-a-half times, and the total moves 66% of hacksaw. 4 is twice the speed, 50% the moves, etc, 5 is 2.5 times the speed, 40% the original time
     //done because it's easy to code, and diminising returns on cutting speed make sense as the limiting factor becomes aligning the tool and controlling it instead of the actual cutting
     act.moves_total = moves_before_quality / ( qual / 2 );
     add_msg_debug( debugmode::DF_ACTIVITY, "%s moves_total: %d", act.id().str(), act.moves_total );
     act.moves_left = act.moves_total;
 }
 
 void hacksaw_activity_actor::do_turn( player_activity &/*act*/, Character &who )
 {
     std::string method = "HACKSAW";
 
-    if( tool->ammo_sufficient( &who, method ) ) {
-        int ammo_consumed = tool->ammo_required();
-        std::map<std::string, int>::const_iterator iter = tool->type->ammo_scale.find( method );
-        if( iter != tool->type->ammo_scale.end() ) {
-            ammo_consumed *= iter->second;
-        }
+    if( !veh_pos.has_value() ) {
+        if( tool->ammo_sufficient( &who, method ) ) {
+            int ammo_consumed = tool->ammo_required();
+            std::map<std::string, int>::const_iterator iter = tool->type->ammo_scale.find( method );
+            if( iter != tool->type->ammo_scale.end() ) {
+                ammo_consumed *= iter->second;
+            }
 
-        tool->ammo_consume( ammo_consumed, tool.position(), &who );
-        sfx::play_activity_sound( "tool", "hacksaw", sfx::get_heard_volume( target ) );
-        if( calendar::once_every( 1_minutes ) ) {
-            //~ Sound of a metal sawing tool at work!
-            sounds::sound( target, 15, sounds::sound_t::destructive_activity, _( "grnd grnd grnd" ) );
+            tool->ammo_consume( ammo_consumed, tool.position(), &who );
+            sfx::play_activity_sound( "tool", "hacksaw", sfx::get_heard_volume( target ) );
+            if( calendar::once_every( 1_minutes ) ) {
+                //~ Sound of a metal sawing tool at work!
+                sounds::sound( target, 15, sounds::sound_t::destructive_activity, _( "grnd grnd grnd" ) );
+            }
+        } else {
+            if( who.is_avatar() ) {
+                who.add_msg_if_player( m_bad, _( "Your %1$s ran out of charges." ), tool->tname() );
+            } else { // who.is_npc()
+                add_msg_if_player_sees( who.pos(), _( "%1$s %2$s ran out of charges." ), who.disp_name( false,
+                                        true ), tool->tname() );
+            }
+            who.cancel_activity();
         }
     } else {
-        if( who.is_avatar() ) {
-            who.add_msg_if_player( m_bad, _( "Your %1$s ran out of charges." ), tool->tname() );
-        } else { // who.is_npc()
-            add_msg_if_player_sees( who.pos(), _( "%1$s %2$s ran out of charges." ), who.disp_name( false,
-                                    true ), tool->tname() );
+        map &here = get_map();
+        const optional_vpart_position vp = here.veh_at( veh_pos.value() );
+        if( !vp ) {
+            debugmsg( "Lost ACT_HACKSAW vehicle tool" );
+            return;
+        }
+        vehicle &veh = vp->vehicle();
+        if( vehicle::use_vehicle_tool( veh, veh_pos.value(), type.value(), true ) ) {
+            sfx::play_activity_sound( "tool", "hacksaw", sfx::get_heard_volume( target ) );
+            if( calendar::once_every( 1_minutes ) ) {
+                //~ Sound of a metal sawing tool at work!
+                sounds::sound( target, 15, sounds::sound_t::destructive_activity, _( "grnd grnd grnd" ) );
+            }
+        } else {
+            if( who.is_avatar() ) {
+                who.add_msg_if_player( m_bad, _( "Your %1$s ran out of charges." ), type.value()->nname( 1 ) );
+            } else { // who.is_npc()
+                add_msg_if_player_sees( who.pos(), _( "%1$s %2$s ran out of charges." ), who.disp_name( false,
+                                        true ), type.value()->nname( 1 ) );
+            }
+            who.cancel_activity();
         }
-        who.cancel_activity();
     }
 }
 
 void hacksaw_activity_actor::finish( player_activity &act, Character &who )
 {
     map &here = get_map();
     const activity_data_common *data;
 
     if( here.has_furn( target ) ) {
         const furn_id furn_type = here.furn( target );
         if( !furn_type->hacksaw->valid() ) {
             if( !testing ) {
                 debugmsg( "%s hacksaw is invalid", furn_type.id().str() );
             }
             act.set_to_null();
             return;
         }
 
         const furn_str_id new_furn = furn_type->hacksaw->result();
         if( !new_furn.is_valid() ) {
             if( !testing ) {
                 debugmsg( "hacksaw furniture: %s invalid furniture", new_furn.str() );
             }
             act.set_to_null();
             return;
         }
 
         data = static_cast<const activity_data_common *>( &*furn_type->hacksaw );
         here.furn_set( target, new_furn );
     } else if( !here.ter( target )->is_null() ) {
@@ -1347,61 +1387,62 @@ void hacksaw_activity_actor::finish( player_activity &act, Character &who )
 
     for( const activity_byproduct &byproduct : data->byproducts() ) {
         const int amount = byproduct.roll();
         if( byproduct.item->count_by_charges() ) {
             item byproduct_item( byproduct.item, calendar::turn, amount );
             here.add_item_or_charges( target, byproduct_item );
         } else {
             item byproduct_item( byproduct.item, calendar::turn );
             for( int i = 0; i < amount; ++i ) {
                 here.add_item_or_charges( target, byproduct_item );
             }
         }
     }
 
     if( !data->message().empty() ) {
         who.add_msg_if_player( m_info, data->message().translated() );
     }
 
     act.set_to_null();
 }
 
 //TODO: Make hacksawing resumable with different tools with the same SAW_M quality.
 //Potentially make it possible to resume with different SAW_M quality and recalculate time to completion partway through.
 //This is really not a big deal, and will cost a few minutes of in game time and part of a medium battery charge at worst as someone accidentally cancels the activity_actor and has to start again
 //If a few minutes are life and death, sawing metal may not be the wise choice in the first place.
 bool hacksaw_activity_actor::can_resume_with_internal( const activity_actor &other,
         const Character &/*who*/ ) const
 {
     const hacksaw_activity_actor &actor = static_cast<const hacksaw_activity_actor &>
                                           ( other );
-    return actor.target == target && actor.tool.operator == ( tool );
+    return actor.target == target && ( ( veh_pos.has_value() &&
+                                         veh_pos.value() == actor.veh_pos.value_or( tripoint_max ) ) || actor.tool.operator == ( tool ) );
 }
 
 void hacksaw_activity_actor::serialize( JsonOut &jsout ) const
 {
     jsout.start_object();
     jsout.member( "target", target );
     jsout.member( "tool", tool );
     jsout.end_object();
 }
 
 std::unique_ptr<activity_actor> hacksaw_activity_actor::deserialize( JsonValue &jsin )
 {
     hacksaw_activity_actor actor( {}, {} );
     JsonObject data = jsin.get_object();
     data.read( "target", actor.target );
     data.read( "tool", actor.tool );
     return actor.clone();
 }
 
 static std::string enumerate_ints_to_string( const std::vector<int> &vec )
 {
     return enumerate_as_string( vec, []( const int &it ) {
         return std::to_string( it );
     } );
 }
 
 bikerack_racking_activity_actor::bikerack_racking_activity_actor( const vehicle &parent_vehicle,
         const vehicle &racked_vehicle, const std::vector<int> &racks )
     : racks( racks )
 {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    hotwire_car_activity_actor actor( 0, tripoint_zero );

    JsonObject data = jsin.get_object();

    data.read( "target", actor.target );
    data.read( "moves_total", actor.moves_total );

    return actor.clone();
}

void hacksaw_activity_actor::start( player_activity &act, Character &/*who*/ )
{
    const map &here = get_map();
    int moves_before_quality;

    if( here.has_furn( target ) ) {
        const furn_id furn_type = here.furn( target );
        if( !furn_type->hacksaw->valid() ) {
            if( !testing ) {
                debugmsg( "%s hacksaw is invalid", furn_type.id().str() );
            }
            act.set_to_null();
            return;
        }

        moves_before_quality = to_moves<int>( furn_type->hacksaw->duration() );
    } else if( !here.ter( target )->is_null() ) {
        const ter_id ter_type = here.ter( target );
        if( !ter_type->hacksaw->valid() ) {
            if( !testing ) {
                debugmsg( "%s hacksaw is invalid", ter_type.id().str() );
            }
            act.set_to_null();
            return;
        }
        moves_before_quality = to_moves<int>( ter_type->hacksaw->duration() );
    } else {
        if( !testing ) {
            debugmsg( "hacksaw activity called on invalid terrain" );
        }
        act.set_to_null();
        return;
    }

            item byproduct_item( byproduct.item, calendar::turn );
            for( int i = 0; i < amount; ++i ) {
                here.add_item_or_charges( target, byproduct_item );
            }

```

### The later fix (4ddc33e2b1208b81720367c6bdd235327fb0fe52, 0 days later): Fix: Prevent uninitialized int
```
4ddc33e2b1208b81720367c6bdd235327fb0fe52
2024-01-16
Fix: Prevent uninitialized int

Prevents the following compile error on gcc 13.2.0:
```
In file included from /usr/include/c++/13/algorithm:60,
                 from pch/main-pch.hpp:13:
In function ‘constexpr const _Tp& std::max(const _Tp&, const _Tp&) [with _Tp = int]’,
    inlined from ‘virtual void hacksaw_activity_actor::start(player_activity&, Character&)’ at src/activity_actor.cpp:1257:32:
/usr/include/c++/13/bits/stl_algobase.h:262:7: error: ‘qual’ may be used uninitialized [-Werror=maybe-uninitialized]
  262 |       if (__a < __b)
      |       ^~
src/activity_actor.cpp: In member function ‘virtual void hacksaw_activity_actor::start(player_activity&, Character&)’:
src/activity_actor.cpp:1247:9: note: ‘qual’ was declared here
 1247 |     int qual;
      |         ^~~~
At global scope:
cc1plus: note: unrecognized command-line option ‘-Wno-unknown-warning-option’ may have been intended to silence earlier diagnostics
cc1plus: all warnings being treated as errors
make: *** [Makefile:1060: obj/tiles/activity_actor.o] Error 1
make: *** Waiting for unfinished jobs....
```


diff --git a/src/activity_actor.cpp b/src/activity_actor.cpp
index 472e34fa11..4d0b156e85 100644
--- a/src/activity_actor.cpp
+++ b/src/activity_actor.cpp
@@ -1242,11 +1242,11 @@ void hacksaw_activity_actor::start( player_activity &act, Character &/*who*/ )
         }
         act.set_to_null();
         return;
     }
 
-    int qual;
+    int qual = 0;
     if( type.has_value() ) {
         item veh_tool = item( type.value(), calendar::turn );
         for( const std::pair<const quality_id, int> &quality : type.value()->qualities ) {
             if( quality.first == qual_SAW_M ) {
                 qual = quality.second;

```
