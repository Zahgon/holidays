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

from holidays.calendars.gregorian import OCT
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.holiday_base import HolidayBase


class GermanyStockExchange(HolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Germany Stock Exchange holidays.

    Deutsche Börse Cash Market (Frankfurt Stock Exchange and Xetra) holidays.

    References:
        * <https://web.archive.org/web/20251229141734/https://live.deutsche-boerse.com/en/handeln/trading-calendar>
        * <https://web.archive.org/web/20260309093736/https://www.eurexgroup.com/xetra-en/trading/trading-calendar-and-trading-hours>
        * <https://web.archive.org/web/20260309093724/https://www.market-clock.com/markets/xetra/equities/>
    """

    market = "XETR"
    default_language = "de"
    supported_languages = ("de", "en_US", "th", "uk")
    start_year = 2016

    def __init__(self, *args, **kwargs) -> None:
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, GermanyStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)



class XETR(GermanyStockExchange):
    pass


class XFRA(GermanyStockExchange):
    pass


class GermanyStockExchangeStaticHolidays:
    """Germany Stock Exchange special holidays."""

    special_public_holidays = {
        # Reformation Day.
        2017: (OCT, 31, tr("Reformationstag")),
    }
