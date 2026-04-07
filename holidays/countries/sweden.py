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

from datetime import date
from gettext import gettext as tr

from holidays.calendars.gregorian import (
    MAR,
    SUN,
    _get_all_sundays,
    _get_nth_weekday_from,
    _timedelta,
)
from holidays.constants import BANK, DE_FACTO, OPTIONAL, PUBLIC
from holidays.groups import ChristianHolidays, InternationalHolidays
from holidays.holiday_base import HolidayBase


class Sweden(HolidayBase, ChristianHolidays, InternationalHolidays):
    """Sweden holidays.

    References:
        * <https://sv.wikipedia.org/wiki/Helgdagar_i_Sverige>
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Sweden>
        * [Act 1952:48](https://web.archive.org/web/20250518071409/https://blogs.loc.gov/law/2023/06/midsommar-becomes-weekend-holiday-in-sweden-in-1953-pic-of-the-week/)
        * [Act 1989:253](https://web.archive.org/web/20250414065223/https://www.riksdagen.se/sv/dokument-lagar/dokument/svensk-forfattningssamling/lag-1989253-om-allmanna-helgdagar_sfs-1989-253)
        * <https://sv.wikipedia.org/wiki/Första_maj>
        * <https://sv.wikipedia.org/wiki/Sveriges_nationaldag>
        * <https://sv.wikipedia.org/wiki/Midsommarafton>
        * [Bank Holidays 2025](https://web.archive.org/web/20250811112642/https://www.riksbank.se/sv/press-och-publicerat/kalender/helgdagar-2025/)
        * [Swedish Annual Leave Law (SFS 1977:480)](https://web.archive.org/web/20260106114757/https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/semesterlag-1977480_sfs-1977-480/)

    In Sweden, ALL sundays are considered a holiday.
    Initialize this class with `include_sundays=False` to not include sundays as a holiday.

    Supported holiday categories:

    - PUBLIC: Official public holidays with general time off
    - DE_FACTO: Holidays treated equivalently to public holidays by law
    - BANK: Banking institution holidays
    - OPTIONAL: Optional or cultural observances

    The DE_FACTO category includes:
        - Midsommarafton (Midsummer Eve)
        - Julafton (Christmas Eve)
        - Nyårsafton (New Year's Eve)

    According to Swedish Annual Leave Law (SFS 1977:480, Section 7): "Med söndag
    jämställs allmän helgdag samt midsommarafton, julafton och nyårsafton"
    (Sundays are equivalent to public holidays as well as Midsummer's Eve,
    Christmas Eve, and New Year's Eve).

    These holidays are not official public holidays but must be treated as
    non-working days. For accurate `is_working_day()` calculations, use:
        `Sweden(categories=(PUBLIC, DE_FACTO))`
    """

    # %s (from 2pm).
    begin_time_label = tr("%s (från kl. 14.00)")
    country = "SE"
    default_language = "sv"
    # Act 1952:48.
    start_year = 1953
    supported_categories = (BANK, DE_FACTO, OPTIONAL, PUBLIC)
    supported_languages = ("en_US", "sv", "th", "uk")

    def __init__(self, *args, include_sundays: bool = True, **kwargs):
        """
        Args:
            include_sundays:
                Whether to consider sundays as a holiday (which they are in Sweden)
        """
        self.include_sundays = include_sundays
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)



    def _populate_common(self):
        """Populate holidays that are both optional and bank holidays."""
        pass




class SE(Sweden):
    pass


class SWE(Sweden):
    pass
