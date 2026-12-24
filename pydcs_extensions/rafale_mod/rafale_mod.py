from typing import Any, Dict, List, Set

from dcs import task
from dcs.datalinks.datalink import DataLink
from dcs.planes import PlaneType
from dcs.unitpropertydescription import UnitPropertyDescription
from dcs.weapons_data import Weapons

from game.modsupport import planemod
from pydcs_extensions.weapon_injector import inject_weapons


class WeaponsRafale:
    AN_AAQ_28_LITENING___Targeting_Pod_RAF = {
        "clsid": "{A111396E-D3E8-4b9c-8AC9-2432489304D5}",
        "name": "AN/AAQ-28 LITENING - Targeting Pod",
        "weight": 0,
    }
    ASMP_A = {
        "clsid": "{AGM_84E}",
        "name": "ASMP-A",
        "weight": 628,
    }
    AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = {
        "clsid": "{AT730_2X_GBU-12}",
        "name": "AT730 avec 2x GBU-12 - 500lb Laser Guided Bomb",
        "weight": 645,
    }
    AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = {
        "clsid": "{AT730_2X_GBU-16}",
        "name": "AT730 avec 2x GBU-16 - 1000lb Laser Guided Bomb",
        "weight": 1117,
    }
    AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = {
        "clsid": "{AT730_2X_MK-82}",
        "name": "AT730 avec 2x Mk-82 - 500lb GP Bomb LD",
        "weight": 456,
    }
    AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = {
        "clsid": "{AT730_2X_MK-83}",
        "name": "AT730 avec 2x Mk-83 - 1000lb GP Bomb LD",
        "weight": 908,
    }
    AT730_with_2_x_SBU_38_Hammer_250kg = {
        "clsid": "{RAF_AT730_2X_HAMMER_250}",
        "name": "AT730 with 2 x SBU-38 Hammer 250kg",
        "weight": 767.5,
    }
    Exocet = {
        "clsid": "{AGM_84D}",
        "name": "Exocet",
        "weight": 540,
    }
    Meteor = {
        "clsid": "{METEOR}",
        "name": "Meteor",
        "weight": 190,
    }
    Meteor__Mica_EM = {
        "clsid": "{METEOR_MICA_EM_MIX_L}",
        "name": "Meteor + Mica EM",
        "weight": 380,
    }
    Meteor__Mica_EM_ = {
        "clsid": "{METEOR_MICA_EM_MIX_R}",
        "name": "Meteor + Mica EM",
        "weight": 224,
    }
    Meteor__Mica_IR = {
        "clsid": "{METEOR_MICA_IR_MIX_L}",
        "name": "Meteor + Mica IR",
        "weight": 380,
    }
    Mica_EM_ = {
        "clsid": "{MICA_EM}",
        "name": "Mica EM",
        "weight": 112,
    }
    Mica_EM__IR = {
        "clsid": "{MICA_MIX_L}",
        "name": "Mica EM + IR",
        "weight": 224,
    }
    Mica_EM_ventral = {
        "clsid": "{MICA_EM_X1C}",
        "name": "Mica EM ventral",
        "weight": 112,
    }
    Mica_EM_x2 = {
        "clsid": "{MICA_EM_X2L}",
        "name": "Mica EM x2",
        "weight": 224,
    }
    Mica_EM_x2_ = {
        "clsid": "{MICA_EM_X2R}",
        "name": "Mica EM x2",
        "weight": 224,
    }
    Mica_EM_x2__ = {
        "clsid": "{MICA_EM_X2C}",
        "name": "Mica EM x2",
        "weight": 224,
    }
    Mica_IR = {
        "clsid": "{AIM-9L}",
        "name": "Mica IR",
        "weight": 112,
    }
    OSF = {
        "clsid": "{AN_ASQ_228}",
        "name": "OSF",
        "weight": 0,
    }
    RPL711 = {
        "clsid": "{RPL711_Ventral}",
        "name": "RPL711",
        "weight": 820,
    }
    RPL711_sous_Aile = {
        "clsid": "{RPL711_Aile}",
        "name": "RPL711 sous Aile",
        "weight": 820,
    }
    RPL751 = {
        "clsid": "{RPL751_Ventral}",
        "name": "RPL751",
        "weight": 1450,
    }
    RPL751_sous_Aile = {
        "clsid": "{RPL751_Aile}",
        "name": "RPL751 sous Aile",
        "weight": 1450,
    }
    SBU_38_Hammer_250kg = {
        "clsid": "{RAF_SBU38_HAMMER_250}",
        "name": "SBU-38 Hammer 250kg",
        "weight": 340,
    }
    SBU_56_Hammer_1000kg = {
        "clsid": "{GBU_31_V_2B}",
        "name": "SBU-56 Hammer 1000kg",
        "weight": 934,
    }
    SBU_56_Hammer_1000kg_Laser_ = {
        "clsid": "{F16A4DE0-116C-4A71-97F0-2CF85B0313EC}",
        "name": "SBU-56 Hammer 1000kg Laser",
        "weight": 1000,
    }
    Scalp = {
        "clsid": "{AGM_84H}",
        "name": "Scalp",
        "weight": 675,
    }
    Talios_Thales = {
        "clsid": "{AAQ-28_LEFT}",
        "name": "Talios Thales",
        "weight": 0,
    }


inject_weapons(WeaponsRafale)


@planemod
class Rafale_B(PlaneType):
    id = "Rafale-B"
    flyable = True
    height = 5.34
    width = 10.9
    length = 15.27
    fuel_max = 4700
    max_speed = 8604
    chaff = 60
    flare = 60
    charge_total = 120
    chaff_charge_size = 1
    flare_charge_size = 1
    eplrs = True
    networked_datalink = True

    @classmethod
    def get_default_datalink(cls) -> DataLink:
        # pydcs only knows stock aircraft. The Rafale mod is Hornet-based.
        return DataLink.for_aircraft_id("FA-18C_hornet")

    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 305

    panel_radio = {
        1: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
        2: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
    }

    callnames: Dict[str, List[str]] = {
        "USA": [
            "Hornet",
            "Squid",
            "Ragin",
            "Roman",
            "Sting",
            "Jury",
            "Joker",
            "Ram",
            "Hawk",
            "Devil",
            "Check",
            "Snake",
        ]
    }

    property_defaults: Dict[str, Any] = {
        "OuterBoard": 0,
        "InnerBoard": 0,
        "HelmetMountedDevice": 1,
        "VoiceCallsignLabel": None,
        "VoiceCallsignNumber": None,
        "STN_L16": None,
    }

    class Properties:

        class OuterBoard:
            id = "OuterBoard"

            class Values:
                Single = 0
                Ripple = 1

        class InnerBoard:
            id = "InnerBoard"

            class Values:
                Single = 0
                Ripple = 1

        class HelmetMountedDevice:
            id = "HelmetMountedDevice"

            class Values:
                Not_installed = 0
                JHMCS = 1
                NVG = 2

        class VoiceCallsignLabel:
            id = "VoiceCallsignLabel"

        class VoiceCallsignNumber:
            id = "VoiceCallsignNumber"

        class STN_L16:
            id = "STN_L16"

    properties = {
        "OuterBoard": UnitPropertyDescription(
            identifier="OuterBoard",
            control="comboList",
            label="Outerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "InnerBoard": UnitPropertyDescription(
            identifier="InnerBoard",
            control="comboList",
            label="Innerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "HelmetMountedDevice": UnitPropertyDescription(
            identifier="HelmetMountedDevice",
            control="comboList",
            label="Helmet Mounted Device",
            player_only=True,
            default=1,
            w_ctrl=150,
            values={
                0: "Not installed",
                1: "JHMCS",
                2: "NVG",
            },
        ),
        "datalink_Label": UnitPropertyDescription(
            identifier="datalink_Label",
            control="label",
            label="DATALINK",
            player_only=False,
            x_lbl=150,
        ),
        "VoiceCallsignLabel": UnitPropertyDescription(
            identifier="VoiceCallsignLabel",
            control="editbox",
            label="Voice Callsign Label",
            player_only=False,
        ),
        "VoiceCallsignNumber": UnitPropertyDescription(
            identifier="VoiceCallsignNumber",
            control="editbox",
            label="Voice Callsign Number",
            player_only=False,
        ),
        "STN_L16": UnitPropertyDescription(
            identifier="STN_L16",
            control="editbox",
            label="STN",
            player_only=False,
        ),
    }

    livery_name = "RAFALE-B"  # from type

    class Pylon1:
        Smokewinder___red = (1, Weapons.Smokewinder___red)
        Smokewinder___green = (1, Weapons.Smokewinder___green)
        Smokewinder___blue = (1, Weapons.Smokewinder___blue)
        Smokewinder___white = (1, Weapons.Smokewinder___white)
        Smokewinder___yellow = (1, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (1, Weapons.Smokewinder___orange)
        Mica_IR = (1, WeaponsRafale.Mica_IR)

    class Pylon2:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (2, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (2, WeaponsRafale.Meteor)
        Meteor__Mica_EM = (2, WeaponsRafale.Meteor__Mica_EM)
        Meteor__Mica_IR = (2, WeaponsRafale.Meteor__Mica_IR)
        Mica_EM_ = (2, WeaponsRafale.Mica_EM_)
        Mica_EM_x2 = (2, WeaponsRafale.Mica_EM_x2)
        Mica_IR = (2, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L = (2, Weapons.LAU_115_LAU_127_AIM_9L)
        Mica_EM__IR = (2, WeaponsRafale.Mica_EM__IR)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            2,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (2, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (2, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (2, WeaponsRafale.SBU_56_Hammer_1000kg)
        Scalp = (2, WeaponsRafale.Scalp)

    class Pylon3:
        RPL711_sous_Aile = (3, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (3, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (3, WeaponsRafale.SBU_38_Hammer_250kg)
        Mica_EM_x2__ = (3, WeaponsRafale.Mica_EM_x2__)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            3,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        ASMP_A = (3, WeaponsRafale.ASMP_A)

    class Pylon4:
        Meteor = (4, WeaponsRafale.Meteor)
        Mica_EM_ = (4, WeaponsRafale.Mica_EM_)
        Talios_Thales = (4, WeaponsRafale.Talios_Thales)
        OSF = (4, WeaponsRafale.OSF)

    class Pylon5:
        RPL711 = (5, WeaponsRafale.RPL711)
        RPL751 = (5, WeaponsRafale.RPL751)
        RPL711_sous_Aile = (5, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (5, WeaponsRafale.RPL751_sous_Aile)
        Mk_84___2000lb_GP_Bomb_LD = (5, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        AN_AAQ_28_LITENING___Targeting_Pod = (
            5,
            WeaponsRafale.AN_AAQ_28_LITENING___Targeting_Pod_RAF,
        )

    class Pylon6:
        Meteor = (6, WeaponsRafale.Meteor)
        Mica_EM_ = (6, WeaponsRafale.Mica_EM_)

    class Pylon7:
        RPL711_sous_Aile = (7, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (7, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (7, WeaponsRafale.SBU_38_Hammer_250kg)

    class Pylon8:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (8, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (8, WeaponsRafale.Meteor)
        Meteor__Mica_EM_ = (8, WeaponsRafale.Meteor__Mica_EM_)
        Mica_EM_ = (8, WeaponsRafale.Mica_EM_)
        Mica_EM_x2_ = (8, WeaponsRafale.Mica_EM_x2_)
        Mica_IR = (8, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L_R = (8, Weapons.LAU_115_LAU_127_AIM_9L_R)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            8,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (8, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (8, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (8, WeaponsRafale.SBU_56_Hammer_1000kg)
        Scalp = (8, WeaponsRafale.Scalp)

    class Pylon9:
        Smokewinder___red = (9, Weapons.Smokewinder___red)
        Smokewinder___green = (9, Weapons.Smokewinder___green)
        Smokewinder___blue = (9, Weapons.Smokewinder___blue)
        Smokewinder___white = (9, Weapons.Smokewinder___white)
        Smokewinder___yellow = (9, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (9, Weapons.Smokewinder___orange)
        Mica_IR = (9, WeaponsRafale.Mica_IR)

    class Pylon10:
        Smoke_Generator___red_ = (10, Weapons.Smoke_Generator___red_)
        Smoke_Generator___green_ = (10, Weapons.Smoke_Generator___green_)
        Smoke_Generator___blue_ = (10, Weapons.Smoke_Generator___blue_)
        Smoke_Generator___white_ = (10, Weapons.Smoke_Generator___white_)
        Smoke_Generator___yellow_ = (10, Weapons.Smoke_Generator___yellow_)
        Smoke_Generator___orange_ = (10, Weapons.Smoke_Generator___orange_)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.PinpointStrike,
        task.CAS,
        task.GroundAttack,
        task.RunwayAttack,
        task.SEAD,
        task.AFAC,
        task.AntishipStrike,
        task.Reconnaissance,
    ]
    task_default = task.CAP


@planemod
class Rafale_BM(PlaneType):
    id = "Rafale-BM"
    flyable = True
    height = 5.34
    width = 10.9
    length = 15.27
    fuel_max = 4700
    max_speed = 8604
    chaff = 60
    flare = 60
    charge_total = 120
    chaff_charge_size = 1
    flare_charge_size = 1
    eplrs = True
    networked_datalink = True

    @classmethod
    def get_default_datalink(cls) -> DataLink:
        # pydcs only knows stock aircraft. The Rafale mod is Hornet-based.
        return DataLink.for_aircraft_id("FA-18C_hornet")

    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 305

    panel_radio = {
        1: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
        2: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
    }

    callnames: Dict[str, List[str]] = {
        "USA": [
            "Hornet",
            "Squid",
            "Ragin",
            "Roman",
            "Sting",
            "Jury",
            "Joker",
            "Ram",
            "Hawk",
            "Devil",
            "Check",
            "Snake",
        ]
    }

    property_defaults: Dict[str, Any] = {
        "OuterBoard": 0,
        "InnerBoard": 0,
        "HelmetMountedDevice": 1,
        "VoiceCallsignLabel": None,
        "VoiceCallsignNumber": None,
        "STN_L16": None,
    }

    class Properties:

        class OuterBoard:
            id = "OuterBoard"

            class Values:
                Single = 0
                Ripple = 1

        class InnerBoard:
            id = "InnerBoard"

            class Values:
                Single = 0
                Ripple = 1

        class HelmetMountedDevice:
            id = "HelmetMountedDevice"

            class Values:
                Not_installed = 0
                JHMCS = 1
                NVG = 2

        class VoiceCallsignLabel:
            id = "VoiceCallsignLabel"

        class VoiceCallsignNumber:
            id = "VoiceCallsignNumber"

        class STN_L16:
            id = "STN_L16"

    properties = {
        "OuterBoard": UnitPropertyDescription(
            identifier="OuterBoard",
            control="comboList",
            label="Outerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "InnerBoard": UnitPropertyDescription(
            identifier="InnerBoard",
            control="comboList",
            label="Innerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "HelmetMountedDevice": UnitPropertyDescription(
            identifier="HelmetMountedDevice",
            control="comboList",
            label="Helmet Mounted Device",
            player_only=True,
            default=1,
            w_ctrl=150,
            values={
                0: "Not installed",
                1: "JHMCS",
                2: "NVG",
            },
        ),
        "datalink_Label": UnitPropertyDescription(
            identifier="datalink_Label",
            control="label",
            label="DATALINK",
            player_only=False,
            x_lbl=150,
        ),
        "VoiceCallsignLabel": UnitPropertyDescription(
            identifier="VoiceCallsignLabel",
            control="editbox",
            label="Voice Callsign Label",
            player_only=False,
        ),
        "VoiceCallsignNumber": UnitPropertyDescription(
            identifier="VoiceCallsignNumber",
            control="editbox",
            label="Voice Callsign Number",
            player_only=False,
        ),
        "STN_L16": UnitPropertyDescription(
            identifier="STN_L16",
            control="editbox",
            label="STN",
            player_only=False,
        ),
    }

    livery_name = "RAFALE-BM"  # from type

    class Pylon1:
        Smokewinder___red = (1, Weapons.Smokewinder___red)
        Smokewinder___green = (1, Weapons.Smokewinder___green)
        Smokewinder___blue = (1, Weapons.Smokewinder___blue)
        Smokewinder___white = (1, Weapons.Smokewinder___white)
        Smokewinder___yellow = (1, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (1, Weapons.Smokewinder___orange)
        Mica_IR = (1, WeaponsRafale.Mica_IR)

    class Pylon2:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (2, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (2, WeaponsRafale.Meteor)
        Meteor__Mica_EM = (2, WeaponsRafale.Meteor__Mica_EM)
        Meteor__Mica_IR = (2, WeaponsRafale.Meteor__Mica_IR)
        Mica_EM_ = (2, WeaponsRafale.Mica_EM_)
        Mica_EM_x2 = (2, WeaponsRafale.Mica_EM_x2)
        Mica_IR = (2, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L = (2, Weapons.LAU_115_LAU_127_AIM_9L)
        Mica_EM__IR = (2, WeaponsRafale.Mica_EM__IR)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            2,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (2, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (2, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (2, WeaponsRafale.SBU_56_Hammer_1000kg)

    class Pylon3:
        RPL711_sous_Aile = (3, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (3, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (3, WeaponsRafale.SBU_38_Hammer_250kg)
        Mica_EM_ventral = (3, WeaponsRafale.Mica_EM_ventral)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            3,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Exocet = (3, WeaponsRafale.Exocet)
        ASMP_A = (3, WeaponsRafale.ASMP_A)
        Scalp = (3, WeaponsRafale.Scalp)

    class Pylon4:
        Meteor = (4, WeaponsRafale.Meteor)
        Mica_EM_ = (4, WeaponsRafale.Mica_EM_)
        Talios_Thales = (4, WeaponsRafale.Talios_Thales)
        OSF = (4, WeaponsRafale.OSF)

    class Pylon5:
        RPL711 = (5, WeaponsRafale.RPL711)
        RPL751 = (5, WeaponsRafale.RPL751)
        RPL711_sous_Aile = (5, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (5, WeaponsRafale.RPL751_sous_Aile)
        Mk_84___2000lb_GP_Bomb_LD = (5, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        AN_AAQ_28_LITENING___Targeting_Pod = (
            5,
            WeaponsRafale.AN_AAQ_28_LITENING___Targeting_Pod_RAF,
        )

    class Pylon6:
        Meteor = (6, WeaponsRafale.Meteor)
        Mica_EM_ = (6, WeaponsRafale.Mica_EM_)

    class Pylon7:
        RPL711_sous_Aile = (7, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (7, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (7, WeaponsRafale.SBU_38_Hammer_250kg)

    class Pylon8:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (8, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (8, WeaponsRafale.Meteor)
        Meteor__Mica_EM_ = (8, WeaponsRafale.Meteor__Mica_EM_)
        Mica_EM_ = (8, WeaponsRafale.Mica_EM_)
        Mica_EM_x2_ = (8, WeaponsRafale.Mica_EM_x2_)
        Mica_IR = (8, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L_R = (8, Weapons.LAU_115_LAU_127_AIM_9L_R)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            8,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (8, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (8, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (8, WeaponsRafale.SBU_56_Hammer_1000kg)

    class Pylon9:
        Smokewinder___red = (9, Weapons.Smokewinder___red)
        Smokewinder___green = (9, Weapons.Smokewinder___green)
        Smokewinder___blue = (9, Weapons.Smokewinder___blue)
        Smokewinder___white = (9, Weapons.Smokewinder___white)
        Smokewinder___yellow = (9, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (9, Weapons.Smokewinder___orange)
        Mica_IR = (9, WeaponsRafale.Mica_IR)

    class Pylon10:
        Smoke_Generator___red_ = (10, Weapons.Smoke_Generator___red_)
        Smoke_Generator___green_ = (10, Weapons.Smoke_Generator___green_)
        Smoke_Generator___blue_ = (10, Weapons.Smoke_Generator___blue_)
        Smoke_Generator___white_ = (10, Weapons.Smoke_Generator___white_)
        Smoke_Generator___yellow_ = (10, Weapons.Smoke_Generator___yellow_)
        Smoke_Generator___orange_ = (10, Weapons.Smoke_Generator___orange_)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.PinpointStrike,
        task.CAS,
        task.GroundAttack,
        task.RunwayAttack,
        task.SEAD,
        task.AFAC,
        task.AntishipStrike,
        task.Reconnaissance,
    ]
    task_default = task.CAP


@planemod
class Rafale_C(PlaneType):
    id = "Rafale-C"
    flyable = True
    height = 5.34
    width = 10.9
    length = 15.27
    fuel_max = 4700
    max_speed = 8604
    chaff = 60
    flare = 60
    charge_total = 120
    chaff_charge_size = 1
    flare_charge_size = 1
    eplrs = True
    networked_datalink = True

    @classmethod
    def get_default_datalink(cls) -> DataLink:
        # pydcs only knows stock aircraft. The Rafale mod is Hornet-based.
        return DataLink.for_aircraft_id("FA-18C_hornet")

    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 305

    panel_radio = {
        1: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
        2: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
    }

    callnames: Dict[str, List[str]] = {
        "USA": [
            "Hornet",
            "Squid",
            "Ragin",
            "Roman",
            "Sting",
            "Jury",
            "Joker",
            "Ram",
            "Hawk",
            "Devil",
            "Check",
            "Snake",
        ]
    }

    property_defaults: Dict[str, Any] = {
        "OuterBoard": 0,
        "InnerBoard": 0,
        "HelmetMountedDevice": 1,
        "VoiceCallsignLabel": None,
        "VoiceCallsignNumber": None,
        "STN_L16": None,
    }

    class Properties:

        class OuterBoard:
            id = "OuterBoard"

            class Values:
                Single = 0
                Ripple = 1

        class InnerBoard:
            id = "InnerBoard"

            class Values:
                Single = 0
                Ripple = 1

        class HelmetMountedDevice:
            id = "HelmetMountedDevice"

            class Values:
                Not_installed = 0
                JHMCS = 1
                NVG = 2

        class VoiceCallsignLabel:
            id = "VoiceCallsignLabel"

        class VoiceCallsignNumber:
            id = "VoiceCallsignNumber"

        class STN_L16:
            id = "STN_L16"

    properties = {
        "OuterBoard": UnitPropertyDescription(
            identifier="OuterBoard",
            control="comboList",
            label="Outerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "InnerBoard": UnitPropertyDescription(
            identifier="InnerBoard",
            control="comboList",
            label="Innerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "HelmetMountedDevice": UnitPropertyDescription(
            identifier="HelmetMountedDevice",
            control="comboList",
            label="Helmet Mounted Device",
            player_only=True,
            default=1,
            w_ctrl=150,
            values={
                0: "Not installed",
                1: "JHMCS",
                2: "NVG",
            },
        ),
        "datalink_Label": UnitPropertyDescription(
            identifier="datalink_Label",
            control="label",
            label="DATALINK",
            player_only=False,
            x_lbl=150,
        ),
        "VoiceCallsignLabel": UnitPropertyDescription(
            identifier="VoiceCallsignLabel",
            control="editbox",
            label="Voice Callsign Label",
            player_only=False,
        ),
        "VoiceCallsignNumber": UnitPropertyDescription(
            identifier="VoiceCallsignNumber",
            control="editbox",
            label="Voice Callsign Number",
            player_only=False,
        ),
        "STN_L16": UnitPropertyDescription(
            identifier="STN_L16",
            control="editbox",
            label="STN",
            player_only=False,
        ),
    }

    livery_name = "RAFALE-C"  # from type

    class Pylon1:
        Smokewinder___red = (1, Weapons.Smokewinder___red)
        Smokewinder___green = (1, Weapons.Smokewinder___green)
        Smokewinder___blue = (1, Weapons.Smokewinder___blue)
        Smokewinder___white = (1, Weapons.Smokewinder___white)
        Smokewinder___yellow = (1, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (1, Weapons.Smokewinder___orange)
        Mica_IR = (1, WeaponsRafale.Mica_IR)

    class Pylon2:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (2, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (2, WeaponsRafale.Meteor)
        Meteor__Mica_EM = (2, WeaponsRafale.Meteor__Mica_EM)
        Meteor__Mica_IR = (2, WeaponsRafale.Meteor__Mica_IR)
        Mica_EM_ = (2, WeaponsRafale.Mica_EM_)
        Mica_EM_x2 = (2, WeaponsRafale.Mica_EM_x2)
        Mica_IR = (2, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L = (2, Weapons.LAU_115_LAU_127_AIM_9L)
        Mica_EM__IR = (2, WeaponsRafale.Mica_EM__IR)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            2,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (2, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (2, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (2, WeaponsRafale.SBU_56_Hammer_1000kg)
        Scalp = (2, WeaponsRafale.Scalp)

    class Pylon3:
        RPL711_sous_Aile = (3, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (3, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (3, WeaponsRafale.SBU_38_Hammer_250kg)
        Mica_EM_x2__ = (3, WeaponsRafale.Mica_EM_x2__)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            3,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        ASMP_A = (3, WeaponsRafale.ASMP_A)

    class Pylon4:
        Meteor = (4, WeaponsRafale.Meteor)
        Mica_EM_ = (4, WeaponsRafale.Mica_EM_)
        Talios_Thales = (4, WeaponsRafale.Talios_Thales)
        OSF = (4, WeaponsRafale.OSF)

    class Pylon5:
        RPL711 = (5, WeaponsRafale.RPL711)
        RPL751 = (5, WeaponsRafale.RPL751)
        RPL711_sous_Aile = (5, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (5, WeaponsRafale.RPL751_sous_Aile)
        Mk_84___2000lb_GP_Bomb_LD = (5, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        AN_AAQ_28_LITENING___Targeting_Pod = (
            5,
            WeaponsRafale.AN_AAQ_28_LITENING___Targeting_Pod_RAF,
        )

    class Pylon6:
        Meteor = (6, WeaponsRafale.Meteor)
        Mica_EM_ = (6, WeaponsRafale.Mica_EM_)

    class Pylon7:
        RPL711_sous_Aile = (7, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (7, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (7, WeaponsRafale.SBU_38_Hammer_250kg)

    class Pylon8:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (8, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (8, WeaponsRafale.Meteor)
        Meteor__Mica_EM_ = (8, WeaponsRafale.Meteor__Mica_EM_)
        Mica_EM_ = (8, WeaponsRafale.Mica_EM_)
        Mica_EM_x2_ = (8, WeaponsRafale.Mica_EM_x2_)
        Mica_IR = (8, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L_R = (8, Weapons.LAU_115_LAU_127_AIM_9L_R)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            8,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (8, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (8, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (8, WeaponsRafale.SBU_56_Hammer_1000kg)
        Scalp = (8, WeaponsRafale.Scalp)

    class Pylon9:
        Smokewinder___red = (9, Weapons.Smokewinder___red)
        Smokewinder___green = (9, Weapons.Smokewinder___green)
        Smokewinder___blue = (9, Weapons.Smokewinder___blue)
        Smokewinder___white = (9, Weapons.Smokewinder___white)
        Smokewinder___yellow = (9, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (9, Weapons.Smokewinder___orange)
        Mica_IR = (9, WeaponsRafale.Mica_IR)

    class Pylon10:
        Smoke_Generator___red_ = (10, Weapons.Smoke_Generator___red_)
        Smoke_Generator___green_ = (10, Weapons.Smoke_Generator___green_)
        Smoke_Generator___blue_ = (10, Weapons.Smoke_Generator___blue_)
        Smoke_Generator___white_ = (10, Weapons.Smoke_Generator___white_)
        Smoke_Generator___yellow_ = (10, Weapons.Smoke_Generator___yellow_)
        Smoke_Generator___orange_ = (10, Weapons.Smoke_Generator___orange_)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.PinpointStrike,
        task.CAS,
        task.GroundAttack,
        task.RunwayAttack,
        task.SEAD,
        task.AFAC,
        task.AntishipStrike,
        task.Reconnaissance,
    ]
    task_default = task.CAP


@planemod
class Rafale_M(PlaneType):
    id = "Rafale-M"
    flyable = True
    height = 5.34
    width = 10.9
    length = 15.27
    fuel_max = 4700
    max_speed = 8604
    chaff = 60
    flare = 60
    charge_total = 120
    chaff_charge_size = 1
    flare_charge_size = 1
    eplrs = True
    networked_datalink = True

    @classmethod
    def get_default_datalink(cls) -> DataLink:
        # pydcs only knows stock aircraft. The Rafale mod is Hornet-based.
        return DataLink.for_aircraft_id("FA-18C_hornet")

    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 305

    panel_radio = {
        1: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
        2: {
            "channels": {
                1: 305,
                2: 264,
                4: 256,
                8: 257,
                16: 261,
                17: 267,
                9: 255,
                18: 251,
                5: 254,
                10: 262,
                20: 266,
                11: 259,
                3: 265,
                6: 250,
                12: 268,
                13: 269,
                7: 270,
                14: 260,
                19: 253,
                15: 263,
            },
        },
    }

    callnames: Dict[str, List[str]] = {
        "USA": [
            "Hornet",
            "Squid",
            "Ragin",
            "Roman",
            "Sting",
            "Jury",
            "Joker",
            "Ram",
            "Hawk",
            "Devil",
            "Check",
            "Snake",
        ]
    }

    property_defaults: Dict[str, Any] = {
        "OuterBoard": 0,
        "InnerBoard": 0,
        "HelmetMountedDevice": 1,
        "VoiceCallsignLabel": None,
        "VoiceCallsignNumber": None,
        "STN_L16": None,
    }

    class Properties:

        class OuterBoard:
            id = "OuterBoard"

            class Values:
                Single = 0
                Ripple = 1

        class InnerBoard:
            id = "InnerBoard"

            class Values:
                Single = 0
                Ripple = 1

        class HelmetMountedDevice:
            id = "HelmetMountedDevice"

            class Values:
                Not_installed = 0
                JHMCS = 1
                NVG = 2

        class VoiceCallsignLabel:
            id = "VoiceCallsignLabel"

        class VoiceCallsignNumber:
            id = "VoiceCallsignNumber"

        class STN_L16:
            id = "STN_L16"

    properties = {
        "OuterBoard": UnitPropertyDescription(
            identifier="OuterBoard",
            control="comboList",
            label="Outerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "InnerBoard": UnitPropertyDescription(
            identifier="InnerBoard",
            control="comboList",
            label="Innerboard rockets mode",
            player_only=True,
            default=0,
            w_ctrl=150,
            values={
                0: "Single",
                1: "Ripple",
            },
        ),
        "HelmetMountedDevice": UnitPropertyDescription(
            identifier="HelmetMountedDevice",
            control="comboList",
            label="Helmet Mounted Device",
            player_only=True,
            default=1,
            w_ctrl=150,
            values={
                0: "Not installed",
                1: "JHMCS",
                2: "NVG",
            },
        ),
        "datalink_Label": UnitPropertyDescription(
            identifier="datalink_Label",
            control="label",
            label="DATALINK",
            player_only=False,
            x_lbl=150,
        ),
        "VoiceCallsignLabel": UnitPropertyDescription(
            identifier="VoiceCallsignLabel",
            control="editbox",
            label="Voice Callsign Label",
            player_only=False,
        ),
        "VoiceCallsignNumber": UnitPropertyDescription(
            identifier="VoiceCallsignNumber",
            control="editbox",
            label="Voice Callsign Number",
            player_only=False,
        ),
        "STN_L16": UnitPropertyDescription(
            identifier="STN_L16",
            control="editbox",
            label="STN",
            player_only=False,
        ),
    }

    livery_name = "RAFALE-M"  # from type

    class Pylon1:
        Smokewinder___red = (1, Weapons.Smokewinder___red)
        Smokewinder___green = (1, Weapons.Smokewinder___green)
        Smokewinder___blue = (1, Weapons.Smokewinder___blue)
        Smokewinder___white = (1, Weapons.Smokewinder___white)
        Smokewinder___yellow = (1, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (1, Weapons.Smokewinder___orange)
        Mica_IR = (1, WeaponsRafale.Mica_IR)

    class Pylon2:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            2,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            2,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (2, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            2,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (2, WeaponsRafale.Meteor)
        Meteor__Mica_EM = (2, WeaponsRafale.Meteor__Mica_EM)
        Meteor__Mica_IR = (2, WeaponsRafale.Meteor__Mica_IR)
        Mica_EM_ = (2, WeaponsRafale.Mica_EM_)
        Mica_EM_x2 = (2, WeaponsRafale.Mica_EM_x2)
        Mica_IR = (2, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L = (2, Weapons.LAU_115_LAU_127_AIM_9L)
        Mica_EM__IR = (2, WeaponsRafale.Mica_EM__IR)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            2,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (2, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (2, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (2, WeaponsRafale.SBU_56_Hammer_1000kg)

    class Pylon3:
        RPL711_sous_Aile = (3, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (3, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (3, WeaponsRafale.SBU_38_Hammer_250kg)
        Mica_EM_ventral = (3, WeaponsRafale.Mica_EM_ventral)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            3,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Exocet = (3, WeaponsRafale.Exocet)
        ASMP_A = (3, WeaponsRafale.ASMP_A)
        Scalp = (3, WeaponsRafale.Scalp)

    class Pylon4:
        Meteor = (4, WeaponsRafale.Meteor)
        Mica_EM_ = (4, WeaponsRafale.Mica_EM_)
        Talios_Thales = (4, WeaponsRafale.Talios_Thales)
        OSF = (4, WeaponsRafale.OSF)

    class Pylon5:
        RPL711 = (5, WeaponsRafale.RPL711)
        RPL751 = (5, WeaponsRafale.RPL751)
        RPL711_sous_Aile = (5, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (5, WeaponsRafale.RPL751_sous_Aile)
        Mk_84___2000lb_GP_Bomb_LD = (5, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        AN_AAQ_28_LITENING___Targeting_Pod = (
            5,
            WeaponsRafale.AN_AAQ_28_LITENING___Targeting_Pod_RAF,
        )

    class Pylon6:
        Meteor = (6, WeaponsRafale.Meteor)
        Mica_EM_ = (6, WeaponsRafale.Mica_EM_)

    class Pylon7:
        RPL711_sous_Aile = (7, WeaponsRafale.RPL711_sous_Aile)
        RPL751_sous_Aile = (7, WeaponsRafale.RPL751_sous_Aile)
        SBU_38_Hammer_250kg = (7, WeaponsRafale.SBU_38_Hammer_250kg)

    class Pylon8:
        AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb = (
            8,
            WeaponsRafale.AT730_avec_2x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        GBU_16___1000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_16___1000lb_Laser_Guided_Bomb,
        )
        AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_82___500lb_GP_Bomb_LD,
        )
        AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD = (
            8,
            WeaponsRafale.AT730_avec_2x_Mk_83___1000lb_GP_Bomb_LD,
        )
        Mk_84___2000lb_GP_Bomb_LD = (8, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb = (
            8,
            Weapons.GBU_24B_B_Paveway_III___2000lb_Laser_Guided_Bomb,
        )
        Meteor = (8, WeaponsRafale.Meteor)
        Meteor__Mica_EM_ = (8, WeaponsRafale.Meteor__Mica_EM_)
        Mica_EM_ = (8, WeaponsRafale.Mica_EM_)
        Mica_EM_x2_ = (8, WeaponsRafale.Mica_EM_x2_)
        Mica_IR = (8, WeaponsRafale.Mica_IR)
        LAU_115_LAU_127_AIM_9L_R = (8, Weapons.LAU_115_LAU_127_AIM_9L_R)
        AT730_with_2_x_SBU_38_Hammer_250kg = (
            8,
            WeaponsRafale.AT730_with_2_x_SBU_38_Hammer_250kg,
        )
        LAU_117_AGM_65F = (8, Weapons.LAU_117_AGM_65F)
        SBU_56_Hammer_1000kg_Laser_ = (8, WeaponsRafale.SBU_56_Hammer_1000kg_Laser_)
        SBU_56_Hammer_1000kg = (8, WeaponsRafale.SBU_56_Hammer_1000kg)

    class Pylon9:
        Smokewinder___red = (9, Weapons.Smokewinder___red)
        Smokewinder___green = (9, Weapons.Smokewinder___green)
        Smokewinder___blue = (9, Weapons.Smokewinder___blue)
        Smokewinder___white = (9, Weapons.Smokewinder___white)
        Smokewinder___yellow = (9, Weapons.Smokewinder___yellow)
        Smokewinder___orange = (9, Weapons.Smokewinder___orange)
        Mica_IR = (9, WeaponsRafale.Mica_IR)

    class Pylon10:
        Smoke_Generator___red_ = (10, Weapons.Smoke_Generator___red_)
        Smoke_Generator___green_ = (10, Weapons.Smoke_Generator___green_)
        Smoke_Generator___blue_ = (10, Weapons.Smoke_Generator___blue_)
        Smoke_Generator___white_ = (10, Weapons.Smoke_Generator___white_)
        Smoke_Generator___yellow_ = (10, Weapons.Smoke_Generator___yellow_)
        Smoke_Generator___orange_ = (10, Weapons.Smoke_Generator___orange_)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.PinpointStrike,
        task.CAS,
        task.GroundAttack,
        task.RunwayAttack,
        task.SEAD,
        task.AFAC,
        task.AntishipStrike,
        task.Reconnaissance,
    ]
    task_default = task.CAP
