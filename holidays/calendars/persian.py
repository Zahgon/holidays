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

from holidays.calendars.gregorian import _timedelta


class _Persian:
    """
    Persian calendar (Solar Hijri) for 1901-2100 years.

    https://en.wikipedia.org/wiki/Solar_Hijri_calendar
    """

    START_YEAR = 1901
    END_YEAR = 2100

    def is_leap_year(self, year: int) -> bool:
        """
        Is Persian year that begins in the specified Gregorian year a leap year.
        """
        pass

    def new_year_date(self, year: int) -> date | None:
        """
        Return Gregorian date of Persian new year (1 Farvardin) in a given Gregorian year.
        """
        pass

    def persian_to_gregorian(self, year: int, j_month: int, j_day: int) -> date | None:
        """
        Return Gregorian date of Persian day and month in a given Gregorian year.
        """
        pass
