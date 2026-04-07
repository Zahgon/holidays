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


class _Mandaean:
    """
    Mandaean calendar for 1901-2100 years.
    https://en.wikipedia.org/wiki/Mandaean_calendar
    """

    # Begin of 445271 Mandaean year.
    START_DATE = date(1901, 8, 16)
    START_YEAR = 1901
    END_YEAR = 2100

    def new_year_date(self, year: int) -> date | None:
        """
        Return Gregorian date of Mandaean new year (1 Dowla) in a given Gregorian year.
        """
        pass

    def mandaean_to_gregorian(self, year: int, month: int, day: int) -> date | None:
        """
        Return Gregorian date of Mandaean day and month of the year that begins in a given
        Gregorian year.
        Extra 5 days inserted after 8th month are considered as 13th month.
        """
        pass
