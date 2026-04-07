#  holidays
#  --------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Authors: Vacanza Team and individual contributors (see CONTRIBUTORS file)
#           dr-prodigy <dr.prodigy.github@gmail.com> (c) 2017-2023
#           ryanss <ryanssdev@icloud.com> (c) 2014-2017
#  Website: https://github.com/vacanza/holidays
#  License: MIT (see LICENSE file)

from gettext import gettext as tr

from holidays.calendars.gregorian import MAR, APR, MON, THU, _timedelta, _get_nth_weekday_of_month
from holidays.constants import HALF_DAY, OPTIONAL, PUBLIC
from holidays.groups import ChristianHolidays, InternationalHolidays
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    MON_ONLY,
    TUE_TO_NONE,
    SAT_TO_NONE,
    SUN_TO_NONE,
    ALL_TO_NEXT_MON,
)


class Switzerland(ObservedHolidayBase, ChristianHolidays, InternationalHolidays):
    """Switzerland holidays.

    References:
        * <https://web.archive.org/web/20250201054902/https://www.bj.admin.ch/dam/bj/de/data/publiservice/service/zivilprozessrecht/kant-feiertage.pdf>
        * <https://web.archive.org/web/20251002085718/https://www.zuerich.com/en/inform-plan/useful-information-and-services/opening-hours-and-public-holidays/feiertage>
        * <https://web.archive.org/web/20251008032850/https://www.stadt-zuerich.ch/de/politik-und-verwaltung/arbeiten-bei-der-stadt/gut-zu-wissen/ferien-urlaub/feiertage-betriebsferientage-bft.html>
        * <https://web.archive.org/web/20230423124030/https://zuercher-bankenverband.ch/zbv/assets/uploads/2021/09/2022-Feiertagsuebersicht.pdf>
        * <https://web.archive.org/web/20251008045946/https://zuercher-bankenverband.ch/zbv/assets/uploads/2022/09/2023-Feiertagsuebersicht.pdf>
        * <https://web.archive.org/web/20251003094601/https://www.timeanddate.com/calendar/seasons.html?year=1900&n=268>
        * <https://de.wikipedia.org/wiki/Feiertage_in_der_Schweiz>
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Switzerland>
    """

    country = "CH"
    default_language = "de"
    start_year = 1801
    subdivisions = (
        "AG",  # Aargau.
        "AI",  # Appenzell Innerrhoden.
        "AR",  # Appenzell Ausserrhoden.
        "BE",  # Bern (Berne).
        "BL",  # Basel-Landschaft.
        "BS",  # Basel-Stadt.
        "FR",  # Freiburg (Fribourg).
        "GE",  # Genève.
        "GL",  # Glarus.
        "GR",  # Graubünden (Grigioni, Grischun).
        "JU",  # Jura.
        "LU",  # Luzern.
        "NE",  # Neuchâtel.
        "NW",  # Nidwalden.
        "OW",  # Obwalden.
        "SG",  # Sankt Gallen.
        "SH",  # Schaffhausen.
        "SO",  # Solothurn.
        "SZ",  # Schwyz.
        "TG",  # Thurgau.
        "TI",  # Ticino.
        "UR",  # Uri.
        "VD",  # Vaud.
        "VS",  # Valais (Wallis).
        "ZG",  # Zug.
        "ZH",  # Zürich.
    )
    subdivisions_aliases = {
        "Aargau": "AG",
        "Appenzell Innerrhoden": "AI",
        "Appenzell Ausserrhoden": "AR",
        "Bern": "BE",
        "Berne": "BE",
        "Basel-Landschaft": "BL",
        "Basel-Stadt": "BS",
        "Freiburg": "FR",
        "Fribourg": "FR",
        "Genève": "GE",
        "Glarus": "GL",
        "Graubünden": "GR",
        "Grigioni": "GR",
        "Grischun": "GR",
        "Jura": "JU",
        "Luzern": "LU",
        "Neuchâtel": "NE",
        "Nidwalden": "NW",
        "Obwalden": "OW",
        "Sankt Gallen": "SG",
        "Schaffhausen": "SH",
        "Solothurn": "SO",
        "Schwyz": "SZ",
        "Thurgau": "TG",
        "Ticino": "TI",
        "Uri": "UR",
        "Vaud": "VD",
        "Valais": "VS",
        "Wallis": "VS",
        "Zug": "ZG",
        "Zürich": "ZH",
    }
    supported_categories = (HALF_DAY, OPTIONAL, PUBLIC)
    supported_languages = ("de", "en_US", "fr", "it", "th", "uk")

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)







































    def _populate_subdiv_zh_common(self):
        """Populate list of holidays observed by both `HALF_DAY` and `OPTIONAL` categories."""
        pass



    @property
    def _vernal_equinox_date(self) -> tuple[int, int]:
        """Return the Vernal Equinox date for Zurich (1902-1951)."""
        pass


class CH(Switzerland):
    pass


class CHE(Switzerland):
    pass
