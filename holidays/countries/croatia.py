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

from holidays.groups import ChristianHolidays, InternationalHolidays
from holidays.holiday_base import HolidayBase


class Croatia(HolidayBase, ChristianHolidays, InternationalHolidays):
    """Croatia holidays.

    References:
        * <https://web.archive.org/web/20250206084954/https://narodne-novine.nn.hr/clanci/sluzbeni/2019_11_110_2212.html>
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Croatia>
        * <https://hr.wikipedia.org/wiki/Blagdani_i_spomendani_u_Hrvatskoj>

    Updated with act 022-03 / 19-01 / 219 of 14 November 2019
    """

    country = "HR"
    default_language = "hr"
    supported_languages = ("en_US", "hr", "uk")
    start_year = 1992

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)



class HR(Croatia):
    pass


class HRV(Croatia):
    pass
