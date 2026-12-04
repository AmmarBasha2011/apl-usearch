"""مولّد تلقائياً — مكتبة usearch لـ APL.

مكتبة usearch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية usearch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

USEARCH_FUNCS = {
    "وسيرتش_بيناري_ماناجير": "usearch.BinaryManager",
    "وسيرتش_بيناري_ماناجير_جلب_بيناري_اسم": "usearch.BinaryManager.get_binary_name",
    "وسيرتش_بيناري_ماناجير_ديتيرمين_دونلود_دير": "usearch.BinaryManager.determine_download_dir",
    "وسيرتش_بيناري_ماناجير_ديتيرمين_دونلود_ورل": "usearch.BinaryManager.determine_download_url",
    "وسيرتش_بيناري_ماناجير_سقليت_فاوند_ور_دونلوديد": "usearch.BinaryManager.sqlite_found_or_downloaded",
    "وسيرتش_سقليت_مسار": "usearch.sqlite_path",
    "وسيرتش_فهرس_باتش_مطابقات": "usearch.index.BatchMatches",
    "وسيرتش_فهرس_باتش_مطابقات_إلى_قائمة": "usearch.index.BatchMatches.to_list",
    "وسيرتش_فهرس_باتش_مطابقات_عدد_مطابقات": "usearch.index.BatchMatches.count_matches",
    "وسيرتش_فهرس_باتش_مطابقات_متوسط_ريكال": "usearch.index.BatchMatches.mean_recall",
    "وسيرتش_فهرس_سيرتش": "usearch.index.search",
    "وسيرتش_فهرس_طابق": "usearch.index.Match",
    "وسيرتش_فهرس_طابق_إلى_صف": "usearch.index.Match.to_tuple",
    "وسيرتش_فهرس_فهرس": "usearch.index.Index",
    "وسيرتش_فهرس_فهرس_أضف": "usearch.index.Index.add",
    "وسيرتش_فهرس_فهرس_احذف": "usearch.index.Index.remove",
    "وسيرتش_فهرس_فهرس_اربط": "usearch.index.Index.join",
    "وسيرتش_فهرس_فهرس_امسح": "usearch.index.Index.clear",
    "وسيرتش_فهرس_فهرس_انسخ": "usearch.index.Index.copy",
    "وسيرتش_فهرس_فهرس_بيرويس_ديستانك": "usearch.index.Index.pairwise_distance",
    "وسيرتش_فهرس_فهرس_جلب": "usearch.index.Index.get",
    "وسيرتش_فهرس_فهرس_حمّل": "usearch.index.Index.load",
    "وسيرتش_فهرس_فهرس_ريستور": "usearch.index.Index.restore",
    "وسيرتش_فهرس_فهرس_ريسيت": "usearch.index.Index.reset",
    "وسيرتش_فهرس_فهرس_رينام": "usearch.index.Index.rename",
    "وسيرتش_فهرس_فهرس_ساف": "usearch.index.Index.save",
    "وسيرتش_فهرس_فهرس_سيرتش": "usearch.index.Index.search",
    "وسيرتش_فهرس_فهرس_عدد": "usearch.index.Index.count",
    "وسيرتش_فهرس_فهرس_عرض": "usearch.index.Index.view",
    "وسيرتش_فهرس_فهرس_كلوستير": "usearch.index.Index.cluster",
    "وسيرتش_فهرس_فهرس_ليفيل_إحصاءات": "usearch.index.Index.level_stats",
    "وسيرتش_فهرس_فهرس_ميتاداتا": "usearch.index.Index.metadata",
    "وسيرتش_فهرس_فهرس_يحتوي": "usearch.index.Index.contains",
    "وسيرتش_فهرس_كلوستيرينج": "usearch.index.Clustering",
    "وسيرتش_فهرس_كلوستيرينج_بلوت_سينترويدس_بوبولاريتي": "usearch.index.Clustering.plot_centroids_popularity",
    "وسيرتش_فهرس_كلوستيرينج_سوبكلوستير": "usearch.index.Clustering.subcluster",
    "وسيرتش_فهرس_كلوستيرينج_ميمبيرس_من": "usearch.index.Clustering.members_of",
    "وسيرتش_فهرس_كمينس": "usearch.index.kmeans",
    "وسيرتش_فهرس_كومبيليد_متري": "usearch.index.CompiledMetric",
    "وسيرتش_فهرس_مطابقات": "usearch.index.Matches",
    "وسيرتش_فهرس_مطابقات_إلى_قائمة": "usearch.index.Matches.to_list",
    "وسيرتش_فهرس_ينديكسيد_مفاتيح": "usearch.index.IndexedKeys",
    "وسيرتش_فهرس_ينديكسيس": "usearch.index.Indexes",
    "وسيرتش_فهرس_ينديكسيس_سيرتش": "usearch.index.Indexes.search",
    "وسيرتش_فهرس_ينديكسيس_ميرج": "usearch.index.Indexes.merge",
    "وسيرتش_فهرس_ينديكسيس_ميرج_مسار": "usearch.index.Indexes.merge_path",
    "وسيرتش_كومبيليد_سكالار_كيند": "usearch.compiled.ScalarKind",
    "وسيرتش_كومبيليد_فهرس": "usearch.compiled.Index",
    "وسيرتش_كومبيليد_فهرس_أضف_كثير": "usearch.compiled.Index.add_many",
    "وسيرتش_كومبيليد_فهرس_إحصاءات": "usearch.compiled.IndexStats",
    "وسيرتش_كومبيليد_فهرس_احذف_كثير": "usearch.compiled.Index.remove_many",
    "وسيرتش_كومبيليد_فهرس_احذف_واحد": "usearch.compiled.Index.remove_one",
    "وسيرتش_كومبيليد_فهرس_اربط": "usearch.compiled.Index.join",
    "وسيرتش_كومبيليد_فهرس_امسح": "usearch.compiled.Index.clear",
    "وسيرتش_كومبيليد_فهرس_انسخ": "usearch.compiled.Index.copy",
    "وسيرتش_كومبيليد_فهرس_بيرويس_ديستانسيس": "usearch.compiled.Index.pairwise_distances",
    "وسيرتش_كومبيليد_فهرس_بيرويس_ديستانك": "usearch.compiled.Index.pairwise_distance",
    "وسيرتش_كومبيليد_فهرس_تشانج_متري": "usearch.compiled.Index.change_metric",
    "وسيرتش_كومبيليد_فهرس_جلب_كثير": "usearch.compiled.Index.get_many",
    "وسيرتش_كومبيليد_فهرس_جلب_مفاتيح_عند_وفسيتس": "usearch.compiled.Index.get_keys_at_offsets",
    "وسيرتش_كومبيليد_فهرس_جلب_مفاتيح_ين_شريحة": "usearch.compiled.Index.get_keys_in_slice",
    "وسيرتش_كومبيليد_فهرس_جلب_مفتاح_عند_وفسيت": "usearch.compiled.Index.get_key_at_offset",
    "وسيرتش_كومبيليد_فهرس_حمّل_فهرس_فروم_بوفير": "usearch.compiled.Index.load_index_from_buffer",
    "وسيرتش_كومبيليد_فهرس_حمّل_فهرس_فروم_مسار": "usearch.compiled.Index.load_index_from_path",
    "وسيرتش_كومبيليد_فهرس_ريسيت": "usearch.compiled.Index.reset",
    "وسيرتش_كومبيليد_فهرس_رينام_كثير_إلى_كثير": "usearch.compiled.Index.rename_many_to_many",
    "وسيرتش_كومبيليد_فهرس_رينام_كثير_إلى_واحد": "usearch.compiled.Index.rename_many_to_one",
    "وسيرتش_كومبيليد_فهرس_رينام_واحد_إلى_واحد": "usearch.compiled.Index.rename_one_to_one",
    "وسيرتش_كومبيليد_فهرس_ساف_فهرس_إلى_بوفير": "usearch.compiled.Index.save_index_to_buffer",
    "وسيرتش_كومبيليد_فهرس_ساف_فهرس_إلى_مسار": "usearch.compiled.Index.save_index_to_path",
    "وسيرتش_كومبيليد_فهرس_سيرتش_كثير": "usearch.compiled.Index.search_many",
    "وسيرتش_كومبيليد_فهرس_عدد_كثير": "usearch.compiled.Index.count_many",
    "وسيرتش_كومبيليد_فهرس_عدد_واحد": "usearch.compiled.Index.count_one",
    "وسيرتش_كومبيليد_فهرس_عرض_فهرس_فروم_بوفير": "usearch.compiled.Index.view_index_from_buffer",
    "وسيرتش_كومبيليد_فهرس_عرض_فهرس_فروم_مسار": "usearch.compiled.Index.view_index_from_path",
    "وسيرتش_كومبيليد_فهرس_كلوستير_فيكتورس": "usearch.compiled.Index.cluster_vectors",
    "وسيرتش_كومبيليد_فهرس_كلوستير_مفاتيح": "usearch.compiled.Index.cluster_keys",
    "وسيرتش_كومبيليد_فهرس_كومباكت": "usearch.compiled.Index.compact",
    "وسيرتش_كومبيليد_فهرس_ليفيل_إحصاءات": "usearch.compiled.Index.level_stats",
    "وسيرتش_كومبيليد_فهرس_يحتوي_كثير": "usearch.compiled.Index.contains_many",
    "وسيرتش_كومبيليد_فهرس_يحتوي_واحد": "usearch.compiled.Index.contains_one",
    "وسيرتش_كومبيليد_متري_سيجناتور": "usearch.compiled.MetricSignature",
    "وسيرتش_كومبيليد_متري_كيند": "usearch.compiled.MetricKind",
    "وسيرتش_كومبيليد_ينديكسيس": "usearch.compiled.Indexes",
    "وسيرتش_كومبيليد_ينديكسيس_سيرتش_كثير": "usearch.compiled.Indexes.search_many",
    "وسيرتش_كومبيليد_ينديكسيس_ميرج": "usearch.compiled.Indexes.merge",
    "وسيرتش_كومبيليد_ينديكسيس_ميرج_باثس": "usearch.compiled.Indexes.merge_paths",
    "وسيرتش_نومبا_جيت": "usearch.numba.jit",
    "وسيرتش_يفال_أضف_تاسك": "usearch.eval.AddTask",
    "وسيرتش_يفال_أضف_تاسك_سليسيس": "usearch.eval.AddTask.slices",
    "وسيرتش_يفال_أضف_تاسك_كلوستيرس": "usearch.eval.AddTask.clusters",
    "وسيرتش_يفال_أضف_تاسك_ينبلاك_شوفل": "usearch.eval.AddTask.inplace_shuffle",
    "وسيرتش_يفال_تاسك_نتيجة": "usearch.eval.TaskResult",
    "وسيرتش_يفال_داتاسيت": "usearch.eval.Dataset",
    "وسيرتش_يفال_داتاسيت_بويلد": "usearch.eval.Dataset.build",
    "وسيرتش_يفال_داتاسيت_كروب_نيغبورس": "usearch.eval.Dataset.crop_neighbors",
    "وسيرتش_يفال_دكج": "usearch.eval.dcg",
    "وسيرتش_يفال_ريليفانك": "usearch.eval.relevance",
    "وسيرتش_يفال_سيرتش_إحصاءات": "usearch.eval.SearchStats",
    "وسيرتش_يفال_سيرتش_تاسك": "usearch.eval.SearchTask",
    "وسيرتش_يفال_سيرتش_تاسك_سليسيس": "usearch.eval.SearchTask.slices",
    "وسيرتش_يفال_سيلف_ريكال": "usearch.eval.self_recall",
    "وسيرتش_يفال_عشوائي_فيكتورس": "usearch.eval.random_vectors",
    "وسيرتش_يفال_ميسور_ثوانٍ": "usearch.eval.measure_seconds",
    "وسيرتش_يفال_ندكج": "usearch.eval.ndcg",
    "وسيرتش_يفال_يفالواتيون": "usearch.eval.Evaluation",
    "وسيرتش_يفال_يفالواتيون_فور_داتاسيت": "usearch.eval.Evaluation.for_dataset",
    "وسيرتش_يو_جويس_نومبي_دتيب_فروم_فيلينام": "usearch.io.guess_numpy_dtype_from_filename",
    "وسيرتش_يو_حمّل_ماتريكس": "usearch.io.load_matrix",
    "وسيرتش_يو_ساف_ماتريكس": "usearch.io.save_matrix",
    "وسيرتش_يو_نومبي_سكالار_حجم": "usearch.io.numpy_scalar_size",
}

USEARCH_CONSTS = {
    "وسيرتش_USES_سيمسيمد": "usearch.USES_SIMSIMD",
    "وسيرتش_USES_سيمسيمد_ديناميك_ديسباتش": "usearch.USES_SIMSIMD_DYNAMIC_DISPATCH",
    "وسيرتش_USES_نومكونج": "usearch.USES_NUMKONG",
    "وسيرتش_USES_نومكونج_ديناميك_ديسباتش": "usearch.USES_NUMKONG_DYNAMIC_DISPATCH",
    "وسيرتش_USES_وبينمب": "usearch.USES_OPENMP",
    "وسيرتش_افتراضي_كونيكتيفيتي": "usearch.DEFAULT_CONNECTIVITY",
    "وسيرتش_افتراضي_يكسبانسيون_ADD": "usearch.DEFAULT_EXPANSION_ADD",
    "وسيرتش_افتراضي_يكسبانسيون_سيرتش": "usearch.DEFAULT_EXPANSION_SEARCH",
    "وسيرتش_فهرس_USES_سيمسيمد": "usearch.index.USES_SIMSIMD",
    "وسيرتش_فهرس_USES_نومكونج": "usearch.index.USES_NUMKONG",
    "وسيرتش_فهرس_USES_وبينمب": "usearch.index.USES_OPENMP",
    "وسيرتش_فهرس_افتراضي_كونيكتيفيتي": "usearch.index.DEFAULT_CONNECTIVITY",
    "وسيرتش_فهرس_افتراضي_يكسبانسيون_ADD": "usearch.index.DEFAULT_EXPANSION_ADD",
    "وسيرتش_فهرس_افتراضي_يكسبانسيون_سيرتش": "usearch.index.DEFAULT_EXPANSION_SEARCH",
    "وسيرتش_فيرسيون_MAJOR": "usearch.VERSION_MAJOR",
    "وسيرتش_فيرسيون_MINOR": "usearch.VERSION_MINOR",
    "وسيرتش_فيرسيون_PATCH": "usearch.VERSION_PATCH",
    "وسيرتش_كومبيليد_USES_سيمسيمد": "usearch.compiled.USES_SIMSIMD",
    "وسيرتش_كومبيليد_USES_سيمسيمد_ديناميك_ديسباتش": "usearch.compiled.USES_SIMSIMD_DYNAMIC_DISPATCH",
    "وسيرتش_كومبيليد_USES_نومكونج": "usearch.compiled.USES_NUMKONG",
    "وسيرتش_كومبيليد_USES_نومكونج_ديناميك_ديسباتش": "usearch.compiled.USES_NUMKONG_DYNAMIC_DISPATCH",
    "وسيرتش_كومبيليد_USES_وبينمب": "usearch.compiled.USES_OPENMP",
    "وسيرتش_كومبيليد_افتراضي_كونيكتيفيتي": "usearch.compiled.DEFAULT_CONNECTIVITY",
    "وسيرتش_كومبيليد_افتراضي_يكسبانسيون_ADD": "usearch.compiled.DEFAULT_EXPANSION_ADD",
    "وسيرتش_كومبيليد_افتراضي_يكسبانسيون_سيرتش": "usearch.compiled.DEFAULT_EXPANSION_SEARCH",
    "وسيرتش_كومبيليد_فيرسيون_MAJOR": "usearch.compiled.VERSION_MAJOR",
    "وسيرتش_كومبيليد_فيرسيون_MINOR": "usearch.compiled.VERSION_MINOR",
    "وسيرتش_كومبيليد_فيرسيون_PATCH": "usearch.compiled.VERSION_PATCH",
}

IMPORT_MODULES = ['usearch', 'usearch.compiled', 'usearch.eval', 'usearch.index', 'usearch.io', 'usearch.numba']
IMPORT_CHECK = r"(?<![\w.])(?:usearch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

USEARCH_HELP = [
    "# usearch - مكتبة usearch للغة APL",
]

_USEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _usearch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in USEARCH_CONSTS:
        return USEARCH_CONSTS[word]
    if word in USEARCH_FUNCS:
        return USEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def USEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _USEARCH_TOKEN.sub(_usearch_replace, text)
