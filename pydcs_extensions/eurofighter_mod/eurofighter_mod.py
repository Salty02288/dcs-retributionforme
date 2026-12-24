from typing import Any, Dict, List, Set

from dcs import task
from dcs.planes import PlaneType
from dcs.unitpropertydescription import UnitPropertyDescription
from dcs.weapons_data import Weapons

from game.modsupport import planemod
from pydcs_extensions.weapon_injector import inject_weapons


class WeaponsEurofighter:
    AIM_132_ASRAAM = {
        "clsid": "{aim132}",
        "name": "AIM-132 ASRAAM",
        "weight": 90,
    }
    CATM_120C_BOGUS = {
        "clsid": "{BOGUS-120}",
        "name": "CATM-120C BOGUS",
        "weight": 161.48,
    }
    CATM_2000 = {
        "clsid": "{CATM-2000}",
        "name": "CATM-2000",
        "weight": 85,
    }
    CATM_2000_BOGUS = {
        "clsid": "{CATM-2000-BOGUS}",
        "name": "CATM-2000 BOGUS",
        "weight": 85,
    }
    Flight_Profile_Recorder_Pod__FPR_ = {
        "clsid": "{FPREF}",
        "name": "Flight Profile Recorder Pod (FPR)",
        "weight": 30,
    }
    Fuel_Tank_1000L = {
        "clsid": "{EF_FuelTank_1000L}",
        "name": "Fuel Tank 1000L",
        "weight": 897,
    }
    GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb = {
        "clsid": "{GBU-48}",
        "name": "GBU-48 Enhanced Paveway II - 1000lb Laser Guided Bomb",
        "weight": 500,
    }
    GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_ = {
        "clsid": "{GBU-48I}",
        "name": "GBU-48 Enhanced Paveway II - 1000lb Laser Guided Bomb (Inert)",
        "weight": 934,
    }
    IrisT = {
        "clsid": "{irist}",
        "name": "IrisT",
        "weight": 85,
    }
    MBDA_Meteor = {
        "clsid": "{Meteor}",
        "name": "MBDA Meteor",
        "weight": 190,
    }
    Mauser_Bk27_27mm_135rnd = {
        "clsid": "{Lenoxbk27mauser2}",
        "name": "Mauser Bk27 27mm 135rnd",
        "weight": 147.35,
    }
    Mauser_Bk27_27mm_150rnd = {
        "clsid": "{Lenoxbk27mauser}",
        "name": "Mauser Bk27 27mm 150rnd",
        "weight": 147.35,
    }
    Mica_EM = {
        "clsid": "{C8E06185-7CD6-4C90-959F-044679E90751}",
        "name": "Mica EM",
        "weight": 112,
    }
    Météor = {
        "clsid": "{40EF17B7-F508-45de-8566-6FFECC0C1AB8}",
        "name": "M\u00e9t\u00e9or",
        "weight": 190,
    }
    No_launcher = {
        "clsid": "{nolauncher}",
        "name": "No launcher",
        "weight": -85,
    }
    Paveway_IV___500lb_Laser_GPS_Guided_Bomb = {
        "clsid": "{Paveway4}",
        "name": "Paveway IV - 500lb Laser/GPS Guided Bomb",
        "weight": 1087,
    }
    Talios_Thales = {
        "clsid": "{AAQ-28_LEFT}",
        "name": "Talios Thales",
        "weight": 0,
    }


inject_weapons(WeaponsEurofighter)


@planemod
class Eurofighter(PlaneType):
    id = "Eurofighter"
    flyable = True
    height = 5.29
    width = 10.95
    length = 15.96
    fuel_max = 4756
    max_speed = 2469.6
    chaff = 320
    flare = 36
    charge_total = 356
    chaff_charge_size = 1
    flare_charge_size = 1
    tacan = True
    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 127.5

    panel_radio = {
        1: {
            "channels": {
                1: 127.5,
                2: 127.5,
                3: 127.5,
                4: 127.5,
                5: 127.5,
                6: 127.5,
                7: 127.5,
                8: 127.5,
                9: 127.5,
                10: 127.5,
                11: 127.5,
                12: 127.5,
                13: 127.5,
                14: 127.5,
                15: 127.5,
                16: 127.5,
                17: 127.5,
                18: 127.5,
                19: 127.5,
                20: 127.5,
                21: 127.5,
                22: 127.5,
                23: 127.5,
                24: 127.5,
            },
        },
        2: {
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
                21: 251,
                22: 251,
                23: 251,
                24: 251,
            },
        },
    }

    property_defaults: Dict[str, Any] = {
        "IRST": None,
        "Helmet": None,
        "DA": None,
    }

    class Properties:

        class IRST:
            id = "IRST"

        class Helmet:
            id = "Helmet"

        class DA:
            id = "DA"

    properties = {
        "IRST": UnitPropertyDescription(
            identifier="IRST",
            control="checkbox",
            label="PIRATE IRST System",
            player_only=False,
        ),
        "Helmet": UnitPropertyDescription(
            identifier="Helmet",
            control="checkbox",
            label="Striker II/ACS",
            player_only=False,
        ),
        "DA": UnitPropertyDescription(
            identifier="DA",
            control="checkbox",
            label="Is Development Aircraft 1",
            player_only=False,
        ),
    }

    livery_name = "EUROFIGHTER"  # from type

    class Pylon1:
        IrisT = (1, WeaponsEurofighter.IrisT)
        Flight_Profile_Recorder_Pod__FPR_ = (
            1,
            WeaponsEurofighter.Flight_Profile_Recorder_Pod__FPR_,
        )
        CATM_2000 = (1, WeaponsEurofighter.CATM_2000)
        CATM_2000_BOGUS = (1, WeaponsEurofighter.CATM_2000_BOGUS)
        AIM_132_ASRAAM = (1, WeaponsEurofighter.AIM_132_ASRAAM)
        AIM_9M_Sidewinder_IR_AAM = (1, Weapons.AIM_9M_Sidewinder_IR_AAM)
        Smokewinder___red = (1, Weapons.Smokewinder___red)
        Smokewinder___green = (1, Weapons.Smokewinder___green)
        Smokewinder___blue = (1, Weapons.Smokewinder___blue)
        Smokewinder___white = (1, Weapons.Smokewinder___white)
        Smokewinder___yellow = (1, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (1, Weapons.Smokewinder___orange)
        AN_ASQ_T50_TCTS_Pod___ACMI_Pod = (1, Weapons.AN_ASQ_T50_TCTS_Pod___ACMI_Pod)

    class Pylon2:
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb = (
            2,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb,
        )
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_ = (
            2,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_,
        )
        Paveway_IV___500lb_Laser_GPS_Guided_Bomb = (
            2,
            WeaponsEurofighter.Paveway_IV___500lb_Laser_GPS_Guided_Bomb,
        )
        GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD = (
            2,
            Weapons.GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD,
        )
        Météor = (2, WeaponsEurofighter.Météor)
        IrisT = (2, WeaponsEurofighter.IrisT)
        Flight_Profile_Recorder_Pod__FPR_ = (
            2,
            WeaponsEurofighter.Flight_Profile_Recorder_Pod__FPR_,
        )
        CATM_2000 = (2, WeaponsEurofighter.CATM_2000)
        CATM_2000_BOGUS = (2, WeaponsEurofighter.CATM_2000_BOGUS)
        AIM_132_ASRAAM = (2, WeaponsEurofighter.AIM_132_ASRAAM)
        AIM_9M_Sidewinder_IR_AAM = (2, Weapons.AIM_9M_Sidewinder_IR_AAM)
        MBDA_Meteor = (2, WeaponsEurofighter.MBDA_Meteor)
        Mica_EM = (2, WeaponsEurofighter.Mica_EM)
        No_launcher = (2, WeaponsEurofighter.No_launcher)

    class Pylon3:
        Fuel_Tank_1000L = (3, WeaponsEurofighter.Fuel_Tank_1000L)

    class Pylon4:
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb = (
            4,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb,
        )
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_ = (
            4,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_,
        )
        Paveway_IV___500lb_Laser_GPS_Guided_Bomb = (
            4,
            WeaponsEurofighter.Paveway_IV___500lb_Laser_GPS_Guided_Bomb,
        )
        GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD = (
            4,
            Weapons.GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD,
        )

    class Pylon5:
        Météor = (5, WeaponsEurofighter.Météor)
        CATM_120C_BOGUS = (5, WeaponsEurofighter.CATM_120C_BOGUS)
        MBDA_Meteor = (5, WeaponsEurofighter.MBDA_Meteor)
        Mica_EM = (5, WeaponsEurofighter.Mica_EM)

    class Pylon6:
        Météor = (6, WeaponsEurofighter.Météor)
        CATM_120C_BOGUS = (6, WeaponsEurofighter.CATM_120C_BOGUS)
        MBDA_Meteor = (6, WeaponsEurofighter.MBDA_Meteor)
        Mica_EM = (6, WeaponsEurofighter.Mica_EM)

    class Pylon7:
        Fuel_Tank_1000L = (7, WeaponsEurofighter.Fuel_Tank_1000L)
        Talios_Thales = (7, WeaponsEurofighter.Talios_Thales)

    class Pylon8:
        Météor = (8, WeaponsEurofighter.Météor)
        CATM_120C_BOGUS = (8, WeaponsEurofighter.CATM_120C_BOGUS)
        MBDA_Meteor = (8, WeaponsEurofighter.MBDA_Meteor)
        Mica_EM = (8, WeaponsEurofighter.Mica_EM)

    class Pylon9:
        Météor = (9, WeaponsEurofighter.Météor)
        CATM_120C_BOGUS = (9, WeaponsEurofighter.CATM_120C_BOGUS)
        MBDA_Meteor = (9, WeaponsEurofighter.MBDA_Meteor)
        Mica_EM = (9, WeaponsEurofighter.Mica_EM)

    class Pylon10:
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb = (
            10,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb,
        )
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_ = (
            10,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_,
        )
        Paveway_IV___500lb_Laser_GPS_Guided_Bomb = (
            10,
            WeaponsEurofighter.Paveway_IV___500lb_Laser_GPS_Guided_Bomb,
        )
        GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD = (
            10,
            Weapons.GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD,
        )

    class Pylon11:
        Fuel_Tank_1000L = (11, WeaponsEurofighter.Fuel_Tank_1000L)

    class Pylon12:
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb = (
            12,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb,
        )
        GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_ = (
            12,
            WeaponsEurofighter.GBU_48_Enhanced_Paveway_II___1000lb_Laser_Guided_Bomb__Inert_,
        )
        Paveway_IV___500lb_Laser_GPS_Guided_Bomb = (
            12,
            WeaponsEurofighter.Paveway_IV___500lb_Laser_GPS_Guided_Bomb,
        )
        GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD = (
            12,
            Weapons.GBU_54_V_1_B___LJDAM__500lb_Laser__GPS_Guided_Bomb_LD,
        )
        Météor = (12, WeaponsEurofighter.Météor)
        IrisT = (12, WeaponsEurofighter.IrisT)
        CATM_2000 = (12, WeaponsEurofighter.CATM_2000)
        CATM_2000_BOGUS = (12, WeaponsEurofighter.CATM_2000_BOGUS)
        Flight_Profile_Recorder_Pod__FPR_ = (
            12,
            WeaponsEurofighter.Flight_Profile_Recorder_Pod__FPR_,
        )
        AIM_132_ASRAAM = (12, WeaponsEurofighter.AIM_132_ASRAAM)
        AIM_9M_Sidewinder_IR_AAM = (12, Weapons.AIM_9M_Sidewinder_IR_AAM)
        MBDA_Meteor = (12, WeaponsEurofighter.MBDA_Meteor)
        Mica_EM = (12, WeaponsEurofighter.Mica_EM)
        No_launcher = (12, WeaponsEurofighter.No_launcher)

    class Pylon13:
        IrisT = (13, WeaponsEurofighter.IrisT)
        Flight_Profile_Recorder_Pod__FPR_ = (
            13,
            WeaponsEurofighter.Flight_Profile_Recorder_Pod__FPR_,
        )
        CATM_2000 = (13, WeaponsEurofighter.CATM_2000)
        CATM_2000_BOGUS = (13, WeaponsEurofighter.CATM_2000_BOGUS)
        AIM_132_ASRAAM = (13, WeaponsEurofighter.AIM_132_ASRAAM)
        AIM_9M_Sidewinder_IR_AAM = (13, Weapons.AIM_9M_Sidewinder_IR_AAM)
        Smokewinder___red = (13, Weapons.Smokewinder___red)
        Smokewinder___green = (13, Weapons.Smokewinder___green)
        Smokewinder___blue = (13, Weapons.Smokewinder___blue)
        Smokewinder___white = (13, Weapons.Smokewinder___white)
        Smokewinder___yellow = (13, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (13, Weapons.Smokewinder___orange)

    class Pylon14:
        Mauser_Bk27_27mm_150rnd = (14, WeaponsEurofighter.Mauser_Bk27_27mm_150rnd)
        Mauser_Bk27_27mm_135rnd = (14, WeaponsEurofighter.Mauser_Bk27_27mm_135rnd)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.Reconnaissance,
        task.GroundAttack,
        task.CAS,
        task.AFAC,
        task.SEAD,
        task.RunwayAttack,
        task.AntishipStrike,
    ]
    task_default = task.CAP
