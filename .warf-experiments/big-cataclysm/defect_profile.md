Cataclysm-DDA defect profile (40 past defects). Check a diff for:
- Build breaks (~9): unknown ter_id, unbalanced parens, unbraced if/else edits, wrong arity, std::string = string_id, ^ as power; clang 3.8 uninitialised const, GCC std::min(double, float), RELEASE -Werror int vs size().
- Inverted logic (~8): dropped !, find() != end(), charges_to_use() < charges, get_tools().empty(), std::max for std::min, ALBINO fix on SUNBURN, no lower-is-better flag, has_tool false if none needed.
- Wrong callee or data assumptions (~7): heal() skips hp_cur 0, can_contain wider than put_in, casings_handle needs is_ammo(), memorize_clear_vehicles clears only vp_, popup() logs in tests too, no npc_<what> group, TILES in ASCII mode.
- Arithmetic and unit errors (~6): 480_gram for 4800 g, price times default charges, division by zero charges, size() bytes vs utf8_width, vehicle coords as player offset, unrolled dodge().
- Bookkeeping errors (~5): invlet favourite cache on swaps, pickup totals re-added, activity values/str_values indices, AIM stack idx as item index, food components split per result_mult.
- Order and lifetime (~5): shadowed morale_str/me_mon left uninitialised, TERMY read before set, reset_camp_resources before add_expansion, special_attacks rebuilt by poly() mid-loop.
