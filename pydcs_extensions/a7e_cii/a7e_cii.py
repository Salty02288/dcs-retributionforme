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


class WeaponsA7ECII:
    AERO_1D_300_Gallons_Fuel_Tank__CII = {
        "clsid": "{HB_A6E_AERO1D}",
        "name": "AERO 1D 300 Gallons Fuel Tank ",
        "weight": 998.3513,
    }
    AIM_9D__naval_model__AIM_9J_simulation_ = {
        "clsid": "{A7E_SW_AIM-9D}",
        "name": "AIM-9D (naval model; AIM-9J simulation)",
        "weight": 76.93,
    }
    AIM_9G__naval_model__AIM_9J_simulation_ = {
        "clsid": "{A7E_SW_AIM-9G}",
        "name": "AIM-9G (naval model; AIM-9J simulation)",
        "weight": 76.93,
    }
    _2_x_Mk_83 = {
        "clsid": "{A7E-2-MK83}",
        "name": "2 x Mk 83",
        "weight": 958.8,
    }
    _3_x_Mk_81 = {
        "clsid": "{A7E-3-MK81}",
        "name": "3 x Mk 81",
        "weight": 404.8,
    }
    _3_x_Mk_82 = {
        "clsid": "{A7E-3-MK82}",
        "name": "3 x Mk 82",
        "weight": 734.8,
    }
    _3_x_Mk_82_Snakeye = {
        "clsid": "{A7E-3-MK82SE}",
        "name": "3 x Mk 82 Snakeye",
        "weight": 799.3,
    }
    _3_x_Mk_83 = {
        "clsid": "{A7E-3-MK83}",
        "name": "3 x Mk 83",
        "weight": 1412.8,
    }
    _6_x_Mk_81 = {
        "clsid": "{A7E-6-MK81}",
        "name": "6 x Mk 81",
        "weight": 807.8,
    }
    _6_x_Mk_82 = {
        "clsid": "{A7E-6-MK82}",
        "name": "6 x Mk 82",
        "weight": 1467.8,
    }


inject_weapons(WeaponsA7ECII)


@planemod
class A_7E_Corsair_II(PlaneType):
    id = "A-7E-Corsair-II"
    flyable = True
    height = 4.9022
    width = 11.811
    length = 14.0716
    fuel_max = 4552.615899216
    max_speed = 963.039168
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
                2: 225,
                3: 230,
                4: 240,
                5: 250,
                6: 260,
                7: 270,
                8: 280,
                9: 290,
                10: 300,
                11: 310,
                12: 320,
                13: 330,
                14: 340,
                15: 350,
                16: 360,
                17: 370,
                18: 380,
                19: 390,
                20: 395,
            },
        },
    }

    property_defaults: Dict[str, Any] = {
        "A7E_BOMB_CCIP": False,
        "A7E_STORED_INS_ALIGNMENT": True,
        "A7E_ILS_RECEIVER": False,
        "A7E_ILS_FREQUENCY": 0,
        "A7E_ICLS_RECEIVER": False,
        "A7E_ICLS_CHANNEL": 0,
        "A7E_MAVERICK": False,
    }

    class Properties:

        class A7E_BOMB_CCIP:
            id = "A7E_BOMB_CCIP"

        class A7E_STORED_INS_ALIGNMENT:
            id = "A7E_STORED_INS_ALIGNMENT"

        class A7E_ILS_RECEIVER:
            id = "A7E_ILS_RECEIVER"

        class A7E_ILS_FREQUENCY:
            id = "A7E_ILS_FREQUENCY"

            class Values:
                Not_tuned = 0
                x_108_10 = 108100
                x_108_15 = 108150
                x_108_30 = 108300
                x_108_35 = 108350
                x_108_50 = 108500
                x_108_55 = 108550
                x_108_70 = 108700
                x_108_75 = 108750
                x_108_90 = 108900
                x_108_95 = 108950
                x_109_10 = 109100
                x_109_15 = 109150
                x_109_30 = 109300
                x_109_35 = 109350
                x_109_50 = 109500
                x_109_55 = 109550
                x_109_70 = 109700
                x_109_75 = 109750
                x_109_90 = 109900
                x_109_95 = 109950
                x_110_10 = 110100
                x_110_15 = 110150
                x_110_30 = 110300
                x_110_35 = 110350
                x_110_50 = 110500
                x_110_55 = 110550
                x_110_70 = 110700
                x_110_75 = 110750
                x_110_90 = 110900
                x_110_95 = 110950
                x_111_10 = 111100
                x_111_15 = 111150
                x_111_30 = 111300
                x_111_35 = 111350
                x_111_50 = 111500
                x_111_55 = 111550
                x_111_70 = 111700
                x_111_75 = 111750
                x_111_90 = 111900
                x_111_95 = 111950

        class A7E_ICLS_RECEIVER:
            id = "A7E_ICLS_RECEIVER"

        class A7E_ICLS_CHANNEL:
            id = "A7E_ICLS_CHANNEL"

            class Values:
                Not_tuned = 0
                x_1 = 1
                x_2 = 2
                x_3 = 3
                x_4 = 4
                x_5 = 5
                x_6 = 6
                x_7 = 7
                x_8 = 8
                x_9 = 9
                x_10 = 10
                x_11 = 11
                x_12 = 12
                x_13 = 13
                x_14 = 14
                x_15 = 15
                x_16 = 16
                x_17 = 17
                x_18 = 18
                x_19 = 19
                x_20 = 20

        class A7E_MAVERICK:
            id = "A7E_MAVERICK"

    properties = {
        "A7E_BOMB_CCIP": UnitPropertyDescription(
            identifier="A7E_BOMB_CCIP",
            control="checkbox",
            label="Bomb CCIP modernization (later-model sim option)",
            default=False,
        ),
        "A7E_STORED_INS_ALIGNMENT": UnitPropertyDescription(
            identifier="A7E_STORED_INS_ALIGNMENT",
            control="checkbox",
            label="Stored INS alignment (uncheck for full alignment)",
            default=True,
        ),
        "A7E_ILS_RECEIVER": UnitPropertyDescription(
            identifier="A7E_ILS_RECEIVER",
            control="checkbox",
            label="ILS receiver (later-model sim option)",
            default=False,
        ),
        "A7E_ILS_FREQUENCY": UnitPropertyDescription(
            identifier="A7E_ILS_FREQUENCY",
            control="comboList",
            label="ILS localizer frequency, MHz",
            default=0,
            w_ctrl=150,
            values={
                0: "Not tuned",
                108100: "108.10",
                108150: "108.15",
                108300: "108.30",
                108350: "108.35",
                108500: "108.50",
                108550: "108.55",
                108700: "108.70",
                108750: "108.75",
                108900: "108.90",
                108950: "108.95",
                109100: "109.10",
                109150: "109.15",
                109300: "109.30",
                109350: "109.35",
                109500: "109.50",
                109550: "109.55",
                109700: "109.70",
                109750: "109.75",
                109900: "109.90",
                109950: "109.95",
                110100: "110.10",
                110150: "110.15",
                110300: "110.30",
                110350: "110.35",
                110500: "110.50",
                110550: "110.55",
                110700: "110.70",
                110750: "110.75",
                110900: "110.90",
                110950: "110.95",
                111100: "111.10",
                111150: "111.15",
                111300: "111.30",
                111350: "111.35",
                111500: "111.50",
                111550: "111.55",
                111700: "111.70",
                111750: "111.75",
                111900: "111.90",
                111950: "111.95",
            },
        ),
        "A7E_ICLS_RECEIVER": UnitPropertyDescription(
            identifier="A7E_ICLS_RECEIVER",
            control="checkbox",
            label="Carrier ICLS receiver (later-model sim option)",
            default=False,
        ),
        "A7E_ICLS_CHANNEL": UnitPropertyDescription(
            identifier="A7E_ICLS_CHANNEL",
            control="comboList",
            label="Carrier ICLS channel",
            default=0,
            w_ctrl=150,
            values={
                0: "Not tuned",
                1: "1",
                2: "2",
                3: "3",
                4: "4",
                5: "5",
                6: "6",
                7: "7",
                8: "8",
                9: "9",
                10: "10",
                11: "11",
                12: "12",
                13: "13",
                14: "14",
                15: "15",
                16: "16",
                17: "17",
                18: "18",
                19: "19",
                20: "20",
            },
        ),
        "A7E_MAVERICK": UnitPropertyDescription(
            identifier="A7E_MAVERICK",
            control="checkbox",
            label="AGM-65 Maverick equipment (later-model sim option)",
            default=False,
        ),
    }

    livery_name = "A-7E-CORSAIR-II"  # from type

    class Pylon1:
        Mk_81___250lb_GP_Bomb_LD = (1, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (1, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_82_Snakeye___500lb_GP_Bomb_HD = (1, Weapons.Mk_82_Snakeye___500lb_GP_Bomb_HD)
        Mk_83___1000lb_GP_Bomb_LD = (1, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (1, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (1, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            1,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        CBLS_200 = (1, Weapons.CBLS_200)
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            1,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            1,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            1,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        AGM_45A_Shrike_ARM__LAU_34_ = (1, Weapons.AGM_45A_Shrike_ARM__LAU_34_)
        AGM_12B_Bullpup_MCLOS_ASM__LAU_34_ = (
            1,
            Weapons.AGM_12B_Bullpup_MCLOS_ASM__LAU_34_,
        )
        AGM_62_Walleye_I___Guided_Weapon_Mk_1__TV_Guided_ = (
            1,
            Weapons.AGM_62_Walleye_I___Guided_Weapon_Mk_1__TV_Guided_,
        )
        LAU_117_AGM_65A = (1, Weapons.LAU_117_AGM_65A)
        LAU_117_AGM_65B = (1, Weapons.LAU_117_AGM_65B)
        LAU_117_AGM_65F = (1, Weapons.LAU_117_AGM_65F)
        AERO_1D_300_Gallons_Fuel_Tank_ = (
            1,
            WeaponsA7ECII.AERO_1D_300_Gallons_Fuel_Tank__CII,
        )
        _3_x_Mk_81 = (1, WeaponsA7ECII._3_x_Mk_81)
        _6_x_Mk_81 = (1, WeaponsA7ECII._6_x_Mk_81)
        _3_x_Mk_82 = (1, WeaponsA7ECII._3_x_Mk_82)
        _6_x_Mk_82 = (1, WeaponsA7ECII._6_x_Mk_82)
        _3_x_Mk_82_Snakeye = (1, WeaponsA7ECII._3_x_Mk_82_Snakeye)
        _2_x_Mk_83 = (1, WeaponsA7ECII._2_x_Mk_83)
        _3_x_Mk_83 = (1, WeaponsA7ECII._3_x_Mk_83)

    class Pylon2:
        Mk_81___250lb_GP_Bomb_LD = (2, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (2, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_82_Snakeye___500lb_GP_Bomb_HD = (2, Weapons.Mk_82_Snakeye___500lb_GP_Bomb_HD)
        Mk_83___1000lb_GP_Bomb_LD = (2, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (2, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (2, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            2,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        CBLS_200 = (2, Weapons.CBLS_200)
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            2,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            2,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            2,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        LAU_117_AGM_65A = (2, Weapons.LAU_117_AGM_65A)
        LAU_117_AGM_65B = (2, Weapons.LAU_117_AGM_65B)
        LAU_117_AGM_65F = (2, Weapons.LAU_117_AGM_65F)
        _3_x_Mk_81 = (2, WeaponsA7ECII._3_x_Mk_81)
        _6_x_Mk_81 = (2, WeaponsA7ECII._6_x_Mk_81)
        _3_x_Mk_82 = (2, WeaponsA7ECII._3_x_Mk_82)
        _6_x_Mk_82 = (2, WeaponsA7ECII._6_x_Mk_82)
        _3_x_Mk_82_Snakeye = (2, WeaponsA7ECII._3_x_Mk_82_Snakeye)
        _2_x_Mk_83 = (2, WeaponsA7ECII._2_x_Mk_83)
        _3_x_Mk_83 = (2, WeaponsA7ECII._3_x_Mk_83)

    class Pylon3:
        Mk_81___250lb_GP_Bomb_LD = (3, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (3, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_82_Snakeye___500lb_GP_Bomb_HD = (3, Weapons.Mk_82_Snakeye___500lb_GP_Bomb_HD)
        Mk_83___1000lb_GP_Bomb_LD = (3, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (3, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (3, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            3,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        CBLS_200 = (3, Weapons.CBLS_200)
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            3,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            3,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            3,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        LAU_117_AGM_65A = (3, Weapons.LAU_117_AGM_65A)
        LAU_117_AGM_65B = (3, Weapons.LAU_117_AGM_65B)
        LAU_117_AGM_65F = (3, Weapons.LAU_117_AGM_65F)
        AERO_1D_300_Gallons_Fuel_Tank_ = (
            3,
            WeaponsA7ECII.AERO_1D_300_Gallons_Fuel_Tank__CII,
        )
        _3_x_Mk_81 = (3, WeaponsA7ECII._3_x_Mk_81)
        _3_x_Mk_82 = (3, WeaponsA7ECII._3_x_Mk_82)
        _3_x_Mk_82_Snakeye = (3, WeaponsA7ECII._3_x_Mk_82_Snakeye)
        _2_x_Mk_83 = (3, WeaponsA7ECII._2_x_Mk_83)

    class Pylon4:
        AIM_9B_Sidewinder_IR_AAM = (4, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9D__naval_model__AIM_9J_simulation_ = (
            4,
            WeaponsA7ECII.AIM_9D__naval_model__AIM_9J_simulation_,
        )
        AIM_9G__naval_model__AIM_9J_simulation_ = (
            4,
            WeaponsA7ECII.AIM_9G__naval_model__AIM_9J_simulation_,
        )

    class Pylon5:
        AIM_9B_Sidewinder_IR_AAM = (5, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9D__naval_model__AIM_9J_simulation_ = (
            5,
            WeaponsA7ECII.AIM_9D__naval_model__AIM_9J_simulation_,
        )
        AIM_9G__naval_model__AIM_9J_simulation_ = (
            5,
            WeaponsA7ECII.AIM_9G__naval_model__AIM_9J_simulation_,
        )

    class Pylon6:
        Mk_81___250lb_GP_Bomb_LD = (6, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (6, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_82_Snakeye___500lb_GP_Bomb_HD = (6, Weapons.Mk_82_Snakeye___500lb_GP_Bomb_HD)
        Mk_83___1000lb_GP_Bomb_LD = (6, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (6, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (6, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            6,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        CBLS_200 = (6, Weapons.CBLS_200)
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            6,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            6,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            6,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        LAU_117_AGM_65A = (6, Weapons.LAU_117_AGM_65A)
        LAU_117_AGM_65B = (6, Weapons.LAU_117_AGM_65B)
        LAU_117_AGM_65F = (6, Weapons.LAU_117_AGM_65F)
        AERO_1D_300_Gallons_Fuel_Tank_ = (
            6,
            WeaponsA7ECII.AERO_1D_300_Gallons_Fuel_Tank__CII,
        )
        _3_x_Mk_81 = (6, WeaponsA7ECII._3_x_Mk_81)
        _3_x_Mk_82 = (6, WeaponsA7ECII._3_x_Mk_82)
        _3_x_Mk_82_Snakeye = (6, WeaponsA7ECII._3_x_Mk_82_Snakeye)
        _2_x_Mk_83 = (6, WeaponsA7ECII._2_x_Mk_83)

    class Pylon7:
        Mk_81___250lb_GP_Bomb_LD = (7, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (7, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_82_Snakeye___500lb_GP_Bomb_HD = (7, Weapons.Mk_82_Snakeye___500lb_GP_Bomb_HD)
        Mk_83___1000lb_GP_Bomb_LD = (7, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (7, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (7, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            7,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        CBLS_200 = (7, Weapons.CBLS_200)
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            7,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            7,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            7,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        LAU_117_AGM_65A = (7, Weapons.LAU_117_AGM_65A)
        LAU_117_AGM_65B = (7, Weapons.LAU_117_AGM_65B)
        LAU_117_AGM_65F = (7, Weapons.LAU_117_AGM_65F)
        _3_x_Mk_81 = (7, WeaponsA7ECII._3_x_Mk_81)
        _6_x_Mk_81 = (7, WeaponsA7ECII._6_x_Mk_81)
        _3_x_Mk_82 = (7, WeaponsA7ECII._3_x_Mk_82)
        _6_x_Mk_82 = (7, WeaponsA7ECII._6_x_Mk_82)
        _3_x_Mk_82_Snakeye = (7, WeaponsA7ECII._3_x_Mk_82_Snakeye)
        _2_x_Mk_83 = (7, WeaponsA7ECII._2_x_Mk_83)
        _3_x_Mk_83 = (7, WeaponsA7ECII._3_x_Mk_83)

    class Pylon8:
        Mk_81___250lb_GP_Bomb_LD = (8, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (8, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_82_Snakeye___500lb_GP_Bomb_HD = (8, Weapons.Mk_82_Snakeye___500lb_GP_Bomb_HD)
        Mk_83___1000lb_GP_Bomb_LD = (8, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (8, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (8, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            8,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        CBLS_200 = (8, Weapons.CBLS_200)
        LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            8,
            Weapons.LAU_3___19_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            8,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            8,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        AGM_45A_Shrike_ARM__LAU_34_ = (8, Weapons.AGM_45A_Shrike_ARM__LAU_34_)
        AGM_12B_Bullpup_MCLOS_ASM__LAU_34_ = (
            8,
            Weapons.AGM_12B_Bullpup_MCLOS_ASM__LAU_34_,
        )
        AGM_62_Walleye_I___Guided_Weapon_Mk_1__TV_Guided_ = (
            8,
            Weapons.AGM_62_Walleye_I___Guided_Weapon_Mk_1__TV_Guided_,
        )
        LAU_117_AGM_65A = (8, Weapons.LAU_117_AGM_65A)
        LAU_117_AGM_65B = (8, Weapons.LAU_117_AGM_65B)
        LAU_117_AGM_65F = (8, Weapons.LAU_117_AGM_65F)
        AERO_1D_300_Gallons_Fuel_Tank_ = (
            8,
            WeaponsA7ECII.AERO_1D_300_Gallons_Fuel_Tank__CII,
        )
        _3_x_Mk_81 = (8, WeaponsA7ECII._3_x_Mk_81)
        _6_x_Mk_81 = (8, WeaponsA7ECII._6_x_Mk_81)
        _3_x_Mk_82 = (8, WeaponsA7ECII._3_x_Mk_82)
        _6_x_Mk_82 = (8, WeaponsA7ECII._6_x_Mk_82)
        _3_x_Mk_82_Snakeye = (8, WeaponsA7ECII._3_x_Mk_82_Snakeye)
        _2_x_Mk_83 = (8, WeaponsA7ECII._2_x_Mk_83)
        _3_x_Mk_83 = (8, WeaponsA7ECII._3_x_Mk_83)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8}

    tasks = [task.GroundAttack, task.CAS]
    task_default = task.GroundAttack
