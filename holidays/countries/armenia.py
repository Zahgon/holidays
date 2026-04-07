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

from holidays.calendars.gregorian import JAN, FEB, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC
from holidays.calendars.julian import JULIAN_CALENDAR
from holidays.constants import PUBLIC, WORKDAY
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.holiday_base import HolidayBase


class Armenia(HolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Armenia holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Armenia>
        * [Law HO-37 of Mar 16, 1996](https://web.archive.org/web/20260122214757/https://www.arlis.am/hy/acts/259)
        * [Law HO-117 of Dec 22, 2000](https://web.archive.org/web/20250717094812/https://www.arlis.am/hy/acts/801)
        * [Law HO-118 of Dec 22, 2000](https://web.archive.org/web/20250717090032/https://www.arlis.am/hy/acts/802)
        * [Law HO-200 of Jun 24, 2001](https://web.archive.org/web/20250427132425/http://www.parliament.am/legislation.php?sel=show&ID=1274&lang=arm)
        * [Law HO-228 of Oct 11, 2001](https://web.archive.org/web/20250427175053/http://www.parliament.am/legislation.php?ID=1622&lang=arm&sel=show)
        * [Law HO-335 of Jun 04, 2002](https://web.archive.org/web/20251210090018/http://www.parliament.am/legislation.php?sel=show&ID=1623&lang=arm)
        * [Law HO-466 of Dec 19, 2002](https://web.archive.org/web/20251209213043/http://www.parliament.am/legislation.php?sel=show&ID=1624&lang=arm)
        * [Law HO-80 of May 2, 2005](https://web.archive.org/web/20241211151029/http://www.parliament.am/legislation.php?sel=show&ID=2284&lang=arm)
        * [Law HO-105 of Jun 16, 2005](https://web.archive.org/web/20250508000307/http://www.parliament.am/legislation.php?lang=arm&sel=show&ID=2326)
        * [Law HO-100 of Jun 21, 2006](https://web.archive.org/web/20250428015807/http://www.parliament.am/legislation.php?ID=2648&lang=arm&sel=show)
        * [Law HO-221 of Dec 16, 2009](https://web.archive.org/web/20250501031654/http://www.parliament.am/legislation.php?ID=3737&lang=arm&sel=show)
        * [Law HO-134 of Oct 22, 2010](https://web.archive.org/web/20231201154954/http://www.parliament.am/legislation.php?sel=show&ID=3886&lang=arm)
        * [Law HO-127 of May 6, 2011](https://web.archive.org/web/20231201160900/http://www.parliament.am/legislation.php?sel=show&ID=4177&lang=arm)
        * [Law HO-142 of May 21, 2011](https://web.archive.org/web/20251210013331/http://www.parliament.am/legislation.php?sel=show&ID=4198&lang=arm)
        * [Law HO-15 of Apr 15, 2015](https://web.archive.org/web/20250510074755/http://parliament.am/legislation.php?ID=5221&lang=arm&sel=show)
        * [Law HO-187 of Dec 30, 2015](https://web.archive.org/web/20250510003259/http://parliament.am/legislation.php?sel=show&ID=5390&lang=arm)
        * [Law HO-67 of Mar 23, 2017](https://web.archive.org/web/20250428212817/http://www.parliament.am/legislation.php?sel=show&ID=5795&lang=arm)
        * [Law HO-14-N of Apr 19, 2019](https://web.archive.org/web/20231201160233/http://www.parliament.am/legislation.php?sel=show&ID=6551&lang=arm)
        * [Law HO-83-N of Jul 3, 2019](https://web.archive.org/web/20231201160446/http://www.parliament.am/legislation.php?sel=show&ID=6640&lang=arm)
        * [Law HO-191-N of Nov 13, 2019](https://web.archive.org/web/20231201163636/http://www.parliament.am/legislation.php?sel=show&ID=6751&lang=arm)
        * [Law HO-82-N of Mar 15, 2021](https://web.archive.org/web/20231201153032/http://www.parliament.am/legislation.php?sel=show&ID=7506&lang=arm)
        * [Law HO-191-N of May 18, 2021](https://web.archive.org/web/20250505174605/http://www.parliament.am/legislation.php?lang=arm&sel=show&ID=7622)
        * [Law HO-362-N of Nov 29, 2021](https://web.archive.org/web/20250427183056/http://www.parliament.am/legislation.php?sel=show&ID=7828&lang=arm)
        * [Law HO-147-N of May 2, 2024](https://web.archive.org/web/20250427204734/http://www.parliament.am/legislation.php?ID=9191&lang=arm&sel=show)
        * [Law HO-370-N of Nov 7, 2024](https://web.archive.org/web/20250505152132/http://www.parliament.am/legislation.php?sel=show&ID=9424&lang=arm)
        * [Law HO-1-N of Jan 20, 2026](https://web.archive.org/web/20260122152327/http://www.parliament.am/legislation.php?sel=show&ID=10146&lang=arm)
    """

    country = "AM"
    default_language = "hy"
    supported_categories = (PUBLIC, WORKDAY)
    supported_languages = ("en_US", "hy")
    start_year = 1991
    subdivisions = (
        "AG",  # Aragac̣otn.
        "AR",  # Ararat.
        "AV",  # Armavir.
        "ER",  # Erevan.
        "GR",  # Geġark'unik'.
        "KT",  # Kotayk'.
        "LO",  # Loṙi.
        "SH",  # Širak.
        "SU",  # Syunik'.
        "TV",  # Tavuš.
        "VD",  # Vayoć Jor.
    )
    subdivisions_aliases = {
        "Aragac̣otn": "AG",
        "Aragatsotn": "AG",
        "Ararat": "AR",
        "Armavir": "AV",
        "Erevan": "ER",
        "Geġark'unik'": "GR",
        "Gegharkunik": "GR",
        "Kotayk'": "KT",
        "Kotayk": "KT",
        "Loṙi": "LO",
        "Lori": "LO",
        "Širak": "SH",
        "Shirak": "SH",
        "Syunik'": "SU",
        "Syunik": "SU",
        "Tavuš": "TV",
        "Tavush": "TV",
        "Vayoć Jor": "VD",
        "Vayots Dzor": "VD",
    }

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self, JULIAN_CALENDAR)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, ArmeniaStaticHolidays)
        super().__init__(*args, **kwargs)




class AM(Armenia):
    pass


class ARM(Armenia):
    pass


class ArmeniaStaticHolidays:
    """Armenia special holidays.

    Substituted holidays references:
        * [1998](https://web.archive.org/web/20260228163214/https://www.arlis.am/hy/acts/6981)
        * [2000](https://web.archive.org/web/20260228163311/https://www.arlis.am/hy/acts/7838)
        * [2003](https://web.archive.org/web/20260227001546/https://www.arlis.am/hy/acts/10474)
        * 2005:
            * [1](https://web.archive.org/web/20260228190830/https://www.arlis.am/hy/acts/13224)
            * [2](https://web.archive.org/web/20260228161934/https://www.arlis.am/hy/acts/13452)
            * [3](https://web.archive.org/web/20260228162103/https://www.arlis.am/hy/acts/13932)
        * 2006:
            * [1](https://web.archive.org/web/20260228162230/https://www.arlis.am/hy/acts/21549)
            * [2](https://web.archive.org/web/20260228162135/https://www.arlis.am/hy/acts/23593)
        * 2007:
            * [1](https://web.archive.org/web/20260228162206/https://www.arlis.am/hy/acts/29581)
            * [2](https://web.archive.org/web/20260228162223/https://www.arlis.am/hy/acts/34755)
        * 2008:
            * [1](https://web.archive.org/web/20260228162236/https://www.arlis.am/hy/acts/40452)
            * [2](https://web.archive.org/web/20260228162321/https://www.arlis.am/hy/acts/42730)
            * [3](https://web.archive.org/web/20260228162327/https://www.arlis.am/hy/acts/44770)
            * [4](https://web.archive.org/web/20260228162353/https://www.arlis.am/hy/acts/45880)
            * [5](https://web.archive.org/web/20260228162415/https://www.arlis.am/hy/acts/46224)
        * 2009:
            * [1](https://web.archive.org/web/20260228190831/https://www.arlis.am/hy/acts/48427)
            * [2](https://web.archive.org/web/20260320221446/https://www.arlis.am/hy/acts/48654)
            * [3](https://web.archive.org/web/20260228190925/https://www.arlis.am/hy/acts/50635)
        * 2010:
            * [1](https://web.archive.org/web/20260228162913/https://www.arlis.am/hy/acts/55456)
            * [2](https://web.archive.org/web/20260228162942/https://www.arlis.am/hy/acts/55457)
            * [3](https://web.archive.org/web/20260228163040/https://www.arlis.am/hy/acts/60567)
        * 2011:
            * [1](https://web.archive.org/web/20260228163102/https://www.arlis.am/hy/acts/60996)
            * [2](https://web.archive.org/web/20260228163117/https://www.arlis.am/hy/acts/65969)
            * [3](https://web.archive.org/web/20260228163145/https://www.arlis.am/hy/acts/69096)
        * 2012:
            * [1](https://web.archive.org/web/20260228163102/https://www.arlis.am/hy/acts/60996)
            * [2](https://web.archive.org/web/20260228163243/https://www.arlis.am/hy/acts/74278)
            * [3](https://web.archive.org/web/20260228163249/https://www.arlis.am/hy/acts/75441)
            * [4](https://web.archive.org/web/20260228190932/https://www.arlis.am/hy/acts/76805)
        * 2013:
            * [1](https://web.archive.org/web/20260228163323/https://www.arlis.am/hy/acts/80097)
            * [2](https://web.archive.org/web/20260228163334/https://www.arlis.am/hy/acts/82971)
            * [3](https://web.archive.org/web/20260320221500/https://www.arlis.am/hy/acts/83282)
        * [2013-2014](https://web.archive.org/web/20260228163443/https://www.arlis.am/hy/acts/86936)
        * 2015:
            * [1](https://web.archive.org/web/20260228163509/https://www.arlis.am/hy/acts/94257)
            * [2](https://web.archive.org/web/20260228163521/https://www.arlis.am/hy/acts/96650)
            * [3](https://web.archive.org/web/20260228163545/https://www.arlis.am/hy/acts/96794)
            * [4](https://web.archive.org/web/20260228163712/https://www.arlis.am/hy/acts/98926)
            * [5](https://web.archive.org/web/20260228163626/https://www.arlis.am/hy/acts/99539)
        * 2016:
            * [1](https://web.archive.org/web/20260227001423/https://www.arlis.am/hy/acts/103890)
            * [2](https://web.archive.org/web/20260227001500/https://www.arlis.am/hy/acts/104324)
            * [3](https://web.archive.org/web/20260227001718/https://www.arlis.am/hy/acts/108088)
        * 2017:
            * [1](https://web.archive.org/web/20260227001755/https://www.arlis.am/hy/acts/112733)
            * [2](https://web.archive.org/web/20260227001836/https://www.arlis.am/hy/acts/112882)
            * [3](https://web.archive.org/web/20260227001859/https://www.arlis.am/hy/acts/115584)
        * 2018:
            * [1](https://web.archive.org/web/20260227001920/https://www.arlis.am/hy/acts/119427)
            * [2](https://web.archive.org/web/20260227001940/https://www.arlis.am/hy/acts/120476)
            * [3](https://web.archive.org/web/20260227002118/https://www.arlis.am/hy/acts/121651)
            * [4](https://web.archive.org/web/20260227002244/https://www.arlis.am/hy/acts/125762)
            * [5](https://web.archive.org/web/20260228161847/https://www.arlis.am/hy/acts/126944)
        * 2020:
            * [1](https://web.archive.org/web/20260228162022/https://www.arlis.am/hy/acts/138403)
            * [2](https://web.archive.org/web/20260228162041/https://www.arlis.am/hy/acts/139280)
        * [2021](https://web.archive.org/web/20260228162119/https://www.arlis.am/hy/acts/155821)
    """

    # Substituted date format.
    substituted_date_format = tr("%d.%m.%Y")
    # Day off (substituted from %s).
    substituted_label = tr("Հանգստյան օր (հետաձգվել է %s թվականից)")

    special_public_holidays = {
        1998: (DEC, 7, DEC, 12),
        2000: (MAY, 8, MAY, 6),
        2003: (JAN, 3, DEC, 29, 2002),
        2005: (
            (JAN, 3, JAN, 8),
            (MAR, 7, MAR, 5),
            (JUL, 4, JUL, 2),
        ),
        2006: (
            (JAN, 3, JAN, 8),
            (MAY, 8, MAY, 6),
        ),
        2007: (
            (JAN, 3, DEC, 30, 2006),
            (JAN, 4, JAN, 7),
            (APR, 30, APR, 28),
        ),
        2008: (
            (JAN, 3, DEC, 29, 2007),
            (JAN, 4, JAN, 12),
            (MAY, 2, MAY, 4),
            (JUN, 30, JUN, 28),
            (AUG, 18, AUG, 16),
            (SEP, 15, SEP, 13),
        ),
        2009: (
            (JAN, 5, JAN, 10),
            (JAN, 7, DEC, 27, 2008),
            (APR, 13, APR, 18),
            (JUL, 20, JUL, 18),
            (AUG, 17, AUG, 15),
            (SEP, 14, SEP, 12),
        ),
        2010: (
            (JAN, 8, DEC, 26, 2009),
            (APR, 5, APR, 10),
            (JUL, 12, JUL, 17),
            (AUG, 16, AUG, 21),
            (SEP, 13, SEP, 18),
            (SEP, 20, SEP, 11),
        ),
        2011: (
            (MAR, 7, MAR, 12),
            (APR, 25, APR, 30),
            (JUL, 4, JUL, 9),
            (AUG, 1, AUG, 6),
            (AUG, 15, AUG, 20),
            (SEP, 12, SEP, 17),
        ),
        2012: (
            (MAR, 9, MAR, 24),
            (APR, 9, APR, 14),
            (APR, 30, APR, 28),
            (JUL, 6, JUL, 14),
            (JUL, 16, JUL, 21),
            (AUG, 13, AUG, 18),
            (SEP, 17, SEP, 29),
        ),
        2013: (
            (APR, 1, APR, 13),
            (MAY, 10, MAY, 18),
            (MAY, 27, JUN, 1),
            (JUL, 8, JUL, 13),
            (AUG, 19, AUG, 24),
            (SEP, 16, SEP, 28),
            (DEC, 30, DEC, 28),
        ),
        2014: (
            (JAN, 27, FEB, 1),
            (APR, 21, APR, 26),
            (MAY, 2, MAY, 31),
            (JUL, 28, AUG, 2),
            (AUG, 18, AUG, 23),
            (SEP, 15, SEP, 27),
        ),
        2015: (
            (JAN, 8, DEC, 20, 2014),
            (JAN, 9, DEC, 27, 2014),
            (APR, 6, APR, 11),
            (APR, 23, APR, 18),
            (JUL, 13, JUL, 18),
            (SEP, 14, SEP, 19),
        ),
        2016: (
            (MAR, 7, MAR, 12),
            (MAR, 28, APR, 2),
            (SEP, 12, SEP, 24),
        ),
        2017: (
            (APR, 17, MAY, 6),
            (MAY, 8, MAY, 20),
            (SEP, 18, SEP, 23),
        ),
        2018: (
            (MAR, 9, MAR, 17),
            (APR, 2, APR, 7),
            (APR, 30, MAY, 5),
            (OCT, 11, OCT, 27),
            (OCT, 12, NOV, 3),
        ),
        2020: (
            (JAN, 27, FEB, 1),
            (MAY, 29, MAY, 23),
        ),
        2021: (SEP, 20, SEP, 25),
    }

    special_lo_public_holidays = {
        2018: (DEC, 7, DEC, 15),
    }

    special_sh_public_holidays = {
        2018: (DEC, 7, DEC, 15),
    }
