from typing import Any, Dict, Set

from dcs import task
from dcs.planes import PlaneType
from dcs.unitpropertydescription import UnitPropertyDescription
import sys

sys.path.insert(0, "r")
from game import persistency

persistency._dcs_saved_game_folder = "/tmp/sg"
import pydcs_extensions
from dcs.weapons_data import Weapons

from game.modsupport import planemod
from pydcs_extensions.weapon_injector import inject_weapons


class WeaponsF8E:
    AIM_9B_with_AIM_9C_model = {
        "clsid": "{F8E-GAR8-9C-MODEL}",
        "name": "AIM-9B with AIM-9C model",
        "weight": 114.89,
    }
    AIM_9C = {
        "clsid": "{F8E-AIM7E-9C-MODEL}",
        "name": "AIM-9C",
        "weight": 246.9,
    }
    AIM_9C__captive_display_ = {
        "clsid": "{F8E-CAPTIVE-9C}",
        "name": "AIM-9C (captive display)",
        "weight": 95,
    }
    AIM_9D__DCS_AIM_9J_simulation_ = {
        "clsid": "{F8E-S-AIM9D}",
        "name": "AIM-9D (DCS AIM-9J simulation)",
        "weight": 76.93,
    }
    Left_Y_rack___2_x_AIM_9B = {
        "clsid": "{F8E-Y-2-AIM9B-L}",
        "name": "Left Y-rack - 2 x AIM-9B",
        "weight": 229.78,
    }
    Mk_77_mod_4_model__Mk_77_mod_1_simulation_ = {
        "clsid": "{F8E-MK77MOD1}",
        "name": "Mk-77 mod 4 model (Mk-77 mod 1 simulation)",
        "weight": 230,
    }
    Right_Y_rack___2_x_AIM_9B = {
        "clsid": "{F8E-Y-2-AIM9B-R}",
        "name": "Right Y-rack - 2 x AIM-9B",
        "weight": 229.78,
    }
    Y_rack_lower_2_x_Zuni__DCS_Mk_24_HE_ = {
        "clsid": "{F8E-Y-L-2-ZUNI-L}",
        "name": "Y-rack lower: 2 x Zuni (DCS Mk 24 HE)",
        "weight": 147,
    }
    Y_rack_lower_2_x_Zuni__DCS_Mk_24_HE__ = {
        "clsid": "{F8E-Y-L-2-ZUNI-R}",
        "name": "Y-rack lower: 2 x Zuni (DCS Mk 24 HE)",
        "weight": 147,
    }
    Y_rack_lower_AIM_9B = {
        "clsid": "{F8E-Y-L-AIM9B-L}",
        "name": "Y-rack lower: AIM-9B",
        "weight": 74.39,
    }
    Y_rack_lower_AIM_9B_ = {
        "clsid": "{F8E-Y-L-AIM9B-R}",
        "name": "Y-rack lower: AIM-9B",
        "weight": 74.39,
    }
    Y_rack_lower_AIM_9C = {
        "clsid": "{F8E-Y-L-AIM9C-L}",
        "name": "Y-rack lower: AIM-9C",
        "weight": 206.4,
    }
    Y_rack_lower_AIM_9C_ = {
        "clsid": "{F8E-Y-L-AIM9C-R}",
        "name": "Y-rack lower: AIM-9C",
        "weight": 206.4,
    }
    Y_rack_lower_AIM_9D_slot__DCS_AIM_9J_substitute_ = {
        "clsid": "{F8E-Y-L-AIM9D-L}",
        "name": "Y-rack lower: AIM-9D slot (DCS AIM-9J substitute)",
        "weight": 76.93,
    }
    Y_rack_lower_AIM_9D_slot__DCS_AIM_9J_substitute__ = {
        "clsid": "{F8E-Y-L-AIM9D-R}",
        "name": "Y-rack lower: AIM-9D slot (DCS AIM-9J substitute)",
        "weight": 76.93,
    }
    Y_rack_lower_AIM_9J__additional_game_option_ = {
        "clsid": "{F8E-Y-L-AIM9J-L}",
        "name": "Y-rack lower: AIM-9J (additional game option)",
        "weight": 76.93,
    }
    Y_rack_lower_AIM_9J__additional_game_option__ = {
        "clsid": "{F8E-Y-L-AIM9J-R}",
        "name": "Y-rack lower: AIM-9J (additional game option)",
        "weight": 76.93,
    }
    Y_rack_upper_2_x_Zuni__DCS_Mk_24_HE_ = {
        "clsid": "{F8E-Y-U-2-ZUNI-L}",
        "name": "Y-rack upper: 2 x Zuni (DCS Mk 24 HE)",
        "weight": 228,
    }
    Y_rack_upper_2_x_Zuni__DCS_Mk_24_HE__ = {
        "clsid": "{F8E-Y-U-2-ZUNI-R}",
        "name": "Y-rack upper: 2 x Zuni (DCS Mk 24 HE)",
        "weight": 228,
    }
    Y_rack_upper_AIM_9B = {
        "clsid": "{F8E-Y-U-AIM9B-L}",
        "name": "Y-rack upper: AIM-9B",
        "weight": 155.39,
    }
    Y_rack_upper_AIM_9B_ = {
        "clsid": "{F8E-Y-U-AIM9B-R}",
        "name": "Y-rack upper: AIM-9B",
        "weight": 155.39,
    }
    Y_rack_upper_AIM_9C = {
        "clsid": "{F8E-Y-U-AIM9C-L}",
        "name": "Y-rack upper: AIM-9C",
        "weight": 287.4,
    }
    Y_rack_upper_AIM_9C_ = {
        "clsid": "{F8E-Y-U-AIM9C-R}",
        "name": "Y-rack upper: AIM-9C",
        "weight": 287.4,
    }
    Y_rack_upper_AIM_9D_slot__DCS_AIM_9J_substitute_ = {
        "clsid": "{F8E-Y-U-AIM9D-L}",
        "name": "Y-rack upper: AIM-9D slot (DCS AIM-9J substitute)",
        "weight": 157.93,
    }
    Y_rack_upper_AIM_9D_slot__DCS_AIM_9J_substitute__ = {
        "clsid": "{F8E-Y-U-AIM9D-R}",
        "name": "Y-rack upper: AIM-9D slot (DCS AIM-9J substitute)",
        "weight": 157.93,
    }
    Y_rack_upper_AIM_9J__additional_game_option_ = {
        "clsid": "{F8E-Y-U-AIM9J-L}",
        "name": "Y-rack upper: AIM-9J (additional game option)",
        "weight": 157.93,
    }
    Y_rack_upper_AIM_9J__additional_game_option__ = {
        "clsid": "{F8E-Y-U-AIM9J-R}",
        "name": "Y-rack upper: AIM-9J (additional game option)",
        "weight": 157.93,
    }
    _1_x_Mk_83 = {
        "clsid": "{F8E-W-1-MK83}",
        "name": "1 x Mk-83",
        "weight": 454,
    }
    _1_x_Mk_84 = {
        "clsid": "{F8E-W-1-MK84}",
        "name": "1 x Mk-84",
        "weight": 894,
    }
    _2_x_Mk_83_ = {
        "clsid": "{F8E-W-2-MK83}",
        "name": "2 x Mk-83",
        "weight": 958.8,
    }
    _2_x_Zuni__DCS_Mk_24_HE_ = {
        "clsid": "{F8E-S-2-ZUNI-L}",
        "name": "2 x Zuni (DCS Mk 24 HE)",
        "weight": 147,
    }
    _2_x_Zuni__DCS_Mk_24_HE__ = {
        "clsid": "{F8E-S-2-ZUNI-R}",
        "name": "2 x Zuni (DCS Mk 24 HE)",
        "weight": 147,
    }
    _38_x_FFAR__DCS_Mk_5_HEAT_ = {
        "clsid": "{F8E-W-38-FFAR}",
        "name": "38 x FFAR (DCS Mk 5 HEAT)",
        "weight": 452.78,
    }
    _3_x_Mk_81_ = {
        "clsid": "{F8E-W-3-MK81}",
        "name": "3 x Mk-81",
        "weight": 404.8,
    }
    _3_x_Mk_81_Snakeye = {
        "clsid": "{F8E-W-3-MK81SE}",
        "name": "3 x Mk-81 Snakeye",
        "weight": 390.994,
    }
    _3_x_Mk_82_ = {
        "clsid": "{F8E-W-3-MK82}",
        "name": "3 x Mk-82",
        "weight": 734.8,
    }
    _3_x_Mk_82_Snakeye_ = {
        "clsid": "{F8E-W-3-MK82SE}",
        "name": "3 x Mk-82 Snakeye",
        "weight": 799.3,
    }
    _4_x_Mk_82 = {
        "clsid": "{F8E-W-4-MK82}",
        "name": "4 x Mk-82",
        "weight": 1011.8,
    }
    _4_x_Mk_82_Snakeye = {
        "clsid": "{F8E-W-4-MK82SE}",
        "name": "4 x Mk-82 Snakeye",
        "weight": 1097.8,
    }
    _6_x_Mk_81_ = {
        "clsid": "{F8E-W-6-MK81}",
        "name": "6 x Mk-81",
        "weight": 807.8,
    }
    _6_x_Mk_81_Snakeye = {
        "clsid": "{F8E-W-6-MK81SE}",
        "name": "6 x Mk-81 Snakeye",
        "weight": 780.188,
    }
    _8_x_Zuni__DCS_Mk_24_HE_ = {
        "clsid": "{F8E-W-8-ZUNI}",
        "name": "8 x Zuni (DCS Mk 24 HE)",
        "weight": 678.8,
    }


inject_weapons(WeaponsF8E)


@planemod
class F_8E_Crusader(PlaneType):
    id = "F-8E-Crusader"
    flyable = True
    height = 4.8
    width = 10.87
    length = 16.61
    fuel_max = 4158.08
    max_speed = 1800
    chaff = 30
    flare = 30
    charge_total = 60
    chaff_charge_size = 1
    flare_charge_size = 1
    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}

    panel_radio = {
        1: {
            "channels": {
                1: 251,
                2: 251,
                3: 251,
                4: 251,
                5: 251,
                6: 251,
                7: 251,
                8: 251,
                9: 251,
                10: 251,
                11: 251,
                12: 251,
                13: 251,
                14: 251,
                15: 251,
                16: 251,
                17: 251,
                18: 251,
                19: 251,
                20: 251,
            },
        },
    }

    property_defaults: Dict[str, Any] = {
        "F8E_RWR_RETROFIT": False,
    }

    class Properties:

        class F8E_RWR_RETROFIT:
            id = "F8E_RWR_RETROFIT"

    properties = {
        "F8E_RWR_RETROFIT": UnitPropertyDescription(
            identifier="F8E_RWR_RETROFIT",
            control="checkbox",
            label="RWR retrofit fitted (simulated optional equipment)",
            default=False,
        ),
    }

    livery_name = "F-8E-CRUSADER"  # from type

    class Pylon1:
        LAU_7___AIM_9B_Sidewinder_IR_AAM = (1, Weapons.LAU_7___AIM_9B_Sidewinder_IR_AAM)
        Left_Y_rack___2_x_AIM_9B = (1, WeaponsF8E.Left_Y_rack___2_x_AIM_9B)
        AIM_9B_Sidewinder_IR_AAM = (1, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (1, Weapons.AIM_9J_Sidewinder_IR_AAM)
        AIM_9B_with_AIM_9C_model = (1, WeaponsF8E.AIM_9B_with_AIM_9C_model)
        AIM_9C__captive_display_ = (1, WeaponsF8E.AIM_9C__captive_display_)
        AIM_9C = (1, WeaponsF8E.AIM_9C)
        AIM_9D__DCS_AIM_9J_simulation_ = (1, WeaponsF8E.AIM_9D__DCS_AIM_9J_simulation_)
        _2_x_Zuni__DCS_Mk_24_HE_ = (1, WeaponsF8E._2_x_Zuni__DCS_Mk_24_HE_)
        Y_rack_upper_AIM_9B = (1, WeaponsF8E.Y_rack_upper_AIM_9B)
        Y_rack_upper_AIM_9C = (1, WeaponsF8E.Y_rack_upper_AIM_9C)
        Y_rack_upper_AIM_9D_slot__DCS_AIM_9J_substitute_ = (
            1,
            WeaponsF8E.Y_rack_upper_AIM_9D_slot__DCS_AIM_9J_substitute_,
        )
        Y_rack_upper_AIM_9J__additional_game_option_ = (
            1,
            WeaponsF8E.Y_rack_upper_AIM_9J__additional_game_option_,
        )
        Y_rack_upper_2_x_Zuni__DCS_Mk_24_HE_ = (
            1,
            WeaponsF8E.Y_rack_upper_2_x_Zuni__DCS_Mk_24_HE_,
        )

    class Pylon2:
        LAU_7___AIM_9B_Sidewinder_IR_AAM = (2, Weapons.LAU_7___AIM_9B_Sidewinder_IR_AAM)
        Right_Y_rack___2_x_AIM_9B = (2, WeaponsF8E.Right_Y_rack___2_x_AIM_9B)
        AIM_9B_Sidewinder_IR_AAM = (2, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (2, Weapons.AIM_9J_Sidewinder_IR_AAM)
        AIM_9B_with_AIM_9C_model = (2, WeaponsF8E.AIM_9B_with_AIM_9C_model)
        AIM_9C__captive_display_ = (2, WeaponsF8E.AIM_9C__captive_display_)
        AIM_9C = (2, WeaponsF8E.AIM_9C)
        AIM_9D__DCS_AIM_9J_simulation_ = (2, WeaponsF8E.AIM_9D__DCS_AIM_9J_simulation_)
        _2_x_Zuni__DCS_Mk_24_HE__ = (2, WeaponsF8E._2_x_Zuni__DCS_Mk_24_HE__)
        Y_rack_upper_AIM_9B_ = (2, WeaponsF8E.Y_rack_upper_AIM_9B_)
        Y_rack_upper_AIM_9C_ = (2, WeaponsF8E.Y_rack_upper_AIM_9C_)
        Y_rack_upper_AIM_9D_slot__DCS_AIM_9J_substitute__ = (
            2,
            WeaponsF8E.Y_rack_upper_AIM_9D_slot__DCS_AIM_9J_substitute__,
        )
        Y_rack_upper_AIM_9J__additional_game_option__ = (
            2,
            WeaponsF8E.Y_rack_upper_AIM_9J__additional_game_option__,
        )
        Y_rack_upper_2_x_Zuni__DCS_Mk_24_HE__ = (
            2,
            WeaponsF8E.Y_rack_upper_2_x_Zuni__DCS_Mk_24_HE__,
        )

    class Pylon3:
        Y_rack_lower_AIM_9B = (3, WeaponsF8E.Y_rack_lower_AIM_9B)
        Y_rack_lower_AIM_9C = (3, WeaponsF8E.Y_rack_lower_AIM_9C)
        Y_rack_lower_AIM_9D_slot__DCS_AIM_9J_substitute_ = (
            3,
            WeaponsF8E.Y_rack_lower_AIM_9D_slot__DCS_AIM_9J_substitute_,
        )
        Y_rack_lower_AIM_9J__additional_game_option_ = (
            3,
            WeaponsF8E.Y_rack_lower_AIM_9J__additional_game_option_,
        )
        Y_rack_lower_2_x_Zuni__DCS_Mk_24_HE_ = (
            3,
            WeaponsF8E.Y_rack_lower_2_x_Zuni__DCS_Mk_24_HE_,
        )

    class Pylon4:
        Y_rack_lower_AIM_9B_ = (4, WeaponsF8E.Y_rack_lower_AIM_9B_)
        Y_rack_lower_AIM_9C_ = (4, WeaponsF8E.Y_rack_lower_AIM_9C_)
        Y_rack_lower_AIM_9D_slot__DCS_AIM_9J_substitute__ = (
            4,
            WeaponsF8E.Y_rack_lower_AIM_9D_slot__DCS_AIM_9J_substitute__,
        )
        Y_rack_lower_AIM_9J__additional_game_option__ = (
            4,
            WeaponsF8E.Y_rack_lower_AIM_9J__additional_game_option__,
        )
        Y_rack_lower_2_x_Zuni__DCS_Mk_24_HE__ = (
            4,
            WeaponsF8E.Y_rack_lower_2_x_Zuni__DCS_Mk_24_HE__,
        )

    class Pylon5:
        _3_x_Mk_81_ = (5, WeaponsF8E._3_x_Mk_81_)
        _6_x_Mk_81_ = (5, WeaponsF8E._6_x_Mk_81_)
        _3_x_Mk_82_ = (5, WeaponsF8E._3_x_Mk_82_)
        _4_x_Mk_82 = (5, WeaponsF8E._4_x_Mk_82)
        _3_x_Mk_81_Snakeye = (5, WeaponsF8E._3_x_Mk_81_Snakeye)
        _6_x_Mk_81_Snakeye = (5, WeaponsF8E._6_x_Mk_81_Snakeye)
        _3_x_Mk_82_Snakeye_ = (5, WeaponsF8E._3_x_Mk_82_Snakeye_)
        _4_x_Mk_82_Snakeye = (5, WeaponsF8E._4_x_Mk_82_Snakeye)
        _1_x_Mk_83 = (5, WeaponsF8E._1_x_Mk_83)
        _2_x_Mk_83_ = (5, WeaponsF8E._2_x_Mk_83_)
        _1_x_Mk_84 = (5, WeaponsF8E._1_x_Mk_84)
        Mk_84_AIR__BSU_50____2000_lb_GP_Chute_Retarded_Bomb_HD = (
            5,
            Weapons.Mk_84_AIR__BSU_50____2000_lb_GP_Chute_Retarded_Bomb_HD,
        )
        Mk_77_mod_4_model__Mk_77_mod_1_simulation_ = (
            5,
            WeaponsF8E.Mk_77_mod_4_model__Mk_77_mod_1_simulation_,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            5,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            5,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        _38_x_FFAR__DCS_Mk_5_HEAT_ = (5, WeaponsF8E._38_x_FFAR__DCS_Mk_5_HEAT_)
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            5,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _8_x_Zuni__DCS_Mk_24_HE_ = (5, WeaponsF8E._8_x_Zuni__DCS_Mk_24_HE_)
        AGM_12B_Bullpup_MCLOS_ASM__LAU_34_ = (
            5,
            Weapons.AGM_12B_Bullpup_MCLOS_ASM__LAU_34_,
        )
        AGM_45A_Shrike_ARM__LAU_34_ = (5, Weapons.AGM_45A_Shrike_ARM__LAU_34_)
        AGM_45B_Shrike_ARM__LAU_34_ = (5, Weapons.AGM_45B_Shrike_ARM__LAU_34_)

    class Pylon6:
        _3_x_Mk_81_ = (6, WeaponsF8E._3_x_Mk_81_)
        _6_x_Mk_81_ = (6, WeaponsF8E._6_x_Mk_81_)
        _3_x_Mk_82_ = (6, WeaponsF8E._3_x_Mk_82_)
        _4_x_Mk_82 = (6, WeaponsF8E._4_x_Mk_82)
        _3_x_Mk_81_Snakeye = (6, WeaponsF8E._3_x_Mk_81_Snakeye)
        _6_x_Mk_81_Snakeye = (6, WeaponsF8E._6_x_Mk_81_Snakeye)
        _3_x_Mk_82_Snakeye_ = (6, WeaponsF8E._3_x_Mk_82_Snakeye_)
        _4_x_Mk_82_Snakeye = (6, WeaponsF8E._4_x_Mk_82_Snakeye)
        _1_x_Mk_83 = (6, WeaponsF8E._1_x_Mk_83)
        _2_x_Mk_83_ = (6, WeaponsF8E._2_x_Mk_83_)
        _1_x_Mk_84 = (6, WeaponsF8E._1_x_Mk_84)
        Mk_84_AIR__BSU_50____2000_lb_GP_Chute_Retarded_Bomb_HD = (
            6,
            Weapons.Mk_84_AIR__BSU_50____2000_lb_GP_Chute_Retarded_Bomb_HD,
        )
        Mk_77_mod_4_model__Mk_77_mod_1_simulation_ = (
            6,
            WeaponsF8E.Mk_77_mod_4_model__Mk_77_mod_1_simulation_,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            6,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            6,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        _38_x_FFAR__DCS_Mk_5_HEAT_ = (6, WeaponsF8E._38_x_FFAR__DCS_Mk_5_HEAT_)
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            6,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _8_x_Zuni__DCS_Mk_24_HE_ = (6, WeaponsF8E._8_x_Zuni__DCS_Mk_24_HE_)
        AGM_12B_Bullpup_MCLOS_ASM__LAU_34_ = (
            6,
            Weapons.AGM_12B_Bullpup_MCLOS_ASM__LAU_34_,
        )
        AGM_45A_Shrike_ARM__LAU_34_ = (6, Weapons.AGM_45A_Shrike_ARM__LAU_34_)
        AGM_45B_Shrike_ARM__LAU_34_ = (6, Weapons.AGM_45B_Shrike_ARM__LAU_34_)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6}

    tasks = [task.CAP, task.Intercept, task.Reconnaissance, task.CAS, task.GroundAttack]
    task_default = task.CAP
