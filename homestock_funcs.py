"""مولّد تلقائياً — مكتبة homestock لـ APL.

مكتبة homestock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية homestock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HOMESTOCK_FUNCS = {
    "مكتبة_فوليوم_طبّق_طبّق": "homestock.folium_map.Map",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_باسيماب": "homestock.folium_map.Map.add_basemap",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_جدف": "homestock.folium_map.Map.add_gdf",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_جيوجسون": "homestock.folium_map.Map.add_geojson",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_راستير": "homestock.folium_map.Map.add_raster",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_شب": "homestock.folium_map.Map.add_shp",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_فيكتور": "homestock.folium_map.Map.add_vector",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_قسّم_طبّق": "homestock.folium_map.Map.add_split_map",
    "مكتبة_فوليوم_طبّق_طبّق_أضف_لير_كونترول": "homestock.folium_map.Map.add_layer_control",
    "مكتبة_فوليوم_طبّق_طبّق_شو_طبّق": "homestock.folium_map.Map.show_map",
    "مكتبة_كومون_هيلو_ورلد": "homestock.common.hello_world",
    "مكتبة_هوميستوك_سينسوس_بيانات": "homestock.homestock.CensusData",
    "مكتبة_هوميستوك_سينسوس_بيانات_جلب_اكس_بيانات": "homestock.homestock.CensusData.get_acs_data",
    "مكتبة_هوميستوك_سينسوس_بيانات_سيرتش_سينسوس_تابليس": "homestock.homestock.CensusData.search_census_tables",
    "مكتبة_هوميستوك_سينسوس_بيانات_فيتش_جيوجرافي_بيانات": "homestock.homestock.CensusData.fetch_geography_data",
    "مكتبة_هوميستوك_طبّق": "homestock.homestock.Map",
    "مكتبة_هوميستوك_طبّق_أضف_باسيماب": "homestock.homestock.Map.add_basemap",
    "مكتبة_هوميستوك_طبّق_أضف_باسيماب_دروبدون": "homestock.homestock.Map.add_basemap_dropdown",
    "مكتبة_هوميستوك_طبّق_أضف_جيوجسون": "homestock.homestock.Map.add_geojson",
    "مكتبة_هوميستوك_طبّق_أضف_راستير": "homestock.homestock.Map.add_raster",
    "مكتبة_هوميستوك_طبّق_أضف_فيديو": "homestock.homestock.Map.add_video",
    "مكتبة_هوميستوك_طبّق_أضف_فيكتور": "homestock.homestock.Map.add_vector",
    "مكتبة_هوميستوك_طبّق_أضف_لير_كونترول": "homestock.homestock.Map.add_layer_control",
    "مكتبة_هوميستوك_طبّق_أضف_ومس_لير": "homestock.homestock.Map.add_wms_layer",
    "مكتبة_هوميستوك_طبّق_أضف_يماج": "homestock.homestock.Map.add_image",
    "مكتبة_هوميستوك_طبّق_سينتير_وبجيكت": "homestock.homestock.Map.center_object",
    "مكتبة_هوميستوك_طبّق_ضبط_سينتير": "homestock.homestock.Map.set_center",
    "مكتبة_هوميستوك_طبّق_لير": "homestock.homestock.Map.layer",
}

HOMESTOCK_CONSTS = {
}

IMPORT_MODULES = ['homestock', 'homestock.common', 'homestock.folium_map', 'homestock.homestock']
IMPORT_CHECK = r"(?<![\w.])(?:homestock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HOMESTOCK_HELP = [
    "# homestock - مكتبة homestock للغة APL",
]

_HOMESTOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _homestock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HOMESTOCK_CONSTS:
        return HOMESTOCK_CONSTS[word]
    if word in HOMESTOCK_FUNCS:
        return HOMESTOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HOMESTOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HOMESTOCK_TOKEN.sub(_homestock_replace, text)
