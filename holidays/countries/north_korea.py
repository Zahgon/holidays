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

from holidays.calendars.chinese import KOREAN_CALENDAR
from holidays.groups import ChineseCalendarHolidays, InternationalHolidays
from holidays.holiday_base import HolidayBase


class NorthKorea(HolidayBase, ChineseCalendarHolidays, InternationalHolidays):
    """North Korea holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_North_Korea>
        * <https://en.wikipedia.org/wiki/Day_of_Songun>
        * <https://en.wikipedia.org/wiki/Dano_(festival)>
        * <https://en.wikipedia.org/wiki/Cold_Food_Festival>
        * <https://ko.wikipedia.org/wiki/조국해방전쟁_승리_기념일>
        * [2025 Holidays](https://namu.wiki/w/공휴일/북한)
        * [Korean People's Army](https://web.archive.org/web/20250824194534/https://namu.wiki/w/조선인민군)
        * [Founding Day of the Korean People's Revolutionary Army](https://web.archive.org/web/20250909074255/https://www.nocutnews.co.kr/news/1091995)
        * [Holidays and Anniversaries](http://archive.today/2025.09.21-064344/https://unikorea.go.kr/nkhr/current/life/living/daily/?boardId=bbs_0000000000000078&mode=view&cntId=51400)
        * [Day of Songun](http://archive.today/2025.09.21-063344/https://namu.wiki/w/선군절)
        * [2013 North Korea Calendar](https://web.archive.org/web/20250921062305/https://nk.chosun.com/news/articleView.html?idxno=151905)
        * [Daeboreum in North Korea](https://web.archive.org/web/20230210091341/https://www.newsis.com/view/?id=NISX20200207_0000911479)
        * [Day of the Shining Star](https://web.archive.org/web/20250921063234/https://www.munhwa.com/article/11412228)
        * [Day of the Sun](http://archive.today/2025.09.21-063705/https://namu.wiki/w/태양절)
        * [Cheongmyeong Festival](https://web.archive.org/web/20250324201145/https://namu.wiki/w/청명)
    """

    country = "KP"
    default_language = "ko_KP"
    # %s (estimated).
    estimated_label = tr("%s (추정된)")
    start_year = 1948
    supported_languages = ("en_US", "ko_KP")

    def __init__(self, *args, **kwargs):
        ChineseCalendarHolidays.__init__(self, calendar=KOREAN_CALENDAR)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)



class KP(NorthKorea):
    pass


class PRK(NorthKorea):
    pass
