"""مولّد تلقائياً — مكتبة nara_wpe لـ APL.

مكتبة nara_wpe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nara_wpe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NARA_WPE_FUNCS = {
    "نارا_وب_بينتشمارك_ونلين_وب_إعداد_مكرر": "nara_wpe.benchmark_online_wpe.config_iterator",
    "نارا_وب_تف_وب_باتشيد_بلوك_وب_ستيب": "nara_wpe.tf_wpe.batched_block_wpe_step",
    "نارا_وب_تف_وب_باتشيد_ريكورسيف_وب": "nara_wpe.tf_wpe.batched_recursive_wpe",
    "نارا_وب_تف_وب_باتشيد_وب": "nara_wpe.tf_wpe.batched_wpe",
    "نارا_وب_تف_وب_باتشيد_وب_ستيب": "nara_wpe.tf_wpe.batched_wpe_step",
    "نارا_وب_تف_وب_بلوك_وب_ستيب": "nara_wpe.tf_wpe.block_wpe_step",
    "نارا_وب_تف_وب_بيرفورم_صفّي_وبيراتيون": "nara_wpe.tf_wpe.perform_filter_operation",
    "نارا_وب_تف_وب_جلب_بوير": "nara_wpe.tf_wpe.get_power",
    "نارا_وب_تف_وب_جلب_بوير_ونلين": "nara_wpe.tf_wpe.get_power_online",
    "نارا_وب_تف_وب_جلب_بوير_ينفيرس": "nara_wpe.tf_wpe.get_power_inverse",
    "نارا_وب_تف_وب_جلب_صفّي_ماتريكس_كونج": "nara_wpe.tf_wpe.get_filter_matrix_conj",
    "نارا_وب_تف_وب_جلب_كوريلاتيونس": "nara_wpe.tf_wpe.get_correlations",
    "نارا_وب_تف_وب_جلب_كوريلاتيونس_فور_سينجل_فريكوينسي": "nara_wpe.tf_wpe.get_correlations_for_single_frequency",
    "نارا_وب_تف_وب_ريكورسيف_وب": "nara_wpe.tf_wpe.recursive_wpe",
    "نارا_وب_تف_وب_سينجل_فريكوينسي_وب": "nara_wpe.tf_wpe.single_frequency_wpe",
    "نارا_وب_تف_وب_وب": "nara_wpe.tf_wpe.wpe",
    "نارا_وب_تف_وب_وب_ستيب": "nara_wpe.tf_wpe.wpe_step",
    "نارا_وب_تف_وب_ونلين_وب_ستيب": "nara_wpe.tf_wpe.online_wpe_step",
    "نارا_وب_تورتش_وب_بدّل": "nara_wpe.torch_wpe.transpose",
    "نارا_وب_تورتش_وب_بويلد_ي_تيلد": "nara_wpe.torch_wpe.build_y_tilde",
    "نارا_وب_تورتش_وب_تورتش_موفيكسيس": "nara_wpe.torch_wpe.torch_moveaxis",
    "نارا_وب_تورتش_وب_جلب_بوير_ينفيرس": "nara_wpe.torch_wpe.get_power_inverse",
    "نارا_وب_تورتش_وب_هيرميت": "nara_wpe.torch_wpe.hermite",
    "نارا_وب_تورتش_وب_وب_ف_6": "nara_wpe.torch_wpe.wpe_v6",
    "نارا_وب_تورتش_وب_وب_ف_8": "nara_wpe.torch_wpe.wpe_v8",
    "نارا_وب_تيست_وتيلس_إعادة_محاولة": "nara_wpe.test_utils.retry",
    "نارا_وب_تيست_وتيلس_كرر_ويث_سوكسيس_عند_ليست": "nara_wpe.test_utils.repeat_with_success_at_least",
    "نارا_وب_تيست_وتيلس_كويت_تيست_رونير": "nara_wpe.test_utils.QuietTestRunner",
    "نارا_وب_تيست_وتيلس_كويت_تيست_رونير_شغّل": "nara_wpe.test_utils.QuietTestRunner.run",
    "نارا_وب_وب_ابس_سكوار": "nara_wpe.wpe.abs_square",
    "نارا_وب_وب_بويلد_ي_تيلد": "nara_wpe.wpe.build_y_tilde",
    "نارا_وب_وب_بيرفورم_صفّي_وبيراتيون": "nara_wpe.wpe.perform_filter_operation",
    "نارا_وب_وب_بيرفورم_صفّي_وبيراتيون_ف_4": "nara_wpe.wpe.perform_filter_operation_v4",
    "نارا_وب_وب_بيرفورم_صفّي_وبيراتيون_ف_5": "nara_wpe.wpe.perform_filter_operation_v5",
    "نارا_وب_وب_جلب_بسي": "nara_wpe.wpe.get_Psi",
    "نارا_وب_وب_جلب_بسي_نارو": "nara_wpe.wpe.get_Psi_narrow",
    "نارا_وب_وب_جلب_بوير": "nara_wpe.wpe.get_power",
    "نارا_وب_وب_جلب_بوير_ونلين": "nara_wpe.wpe.get_power_online",
    "نارا_وب_وب_جلب_بوير_ينفيرس": "nara_wpe.wpe.get_power_inverse",
    "نارا_وب_وب_جلب_صفّي_ماتريكس_ف_7": "nara_wpe.wpe.get_filter_matrix_v7",
    "نارا_وب_وب_جلب_صفّي_ماتريكس_كونج": "nara_wpe.wpe.get_filter_matrix_conj",
    "نارا_وب_وب_جلب_صفّي_ماتريكس_كونج_ف_5": "nara_wpe.wpe.get_filter_matrix_conj_v5",
    "نارا_وب_وب_جلب_صفّي_ماتريكس_كونج_ف_6": "nara_wpe.wpe.get_filter_matrix_conj_v6",
    "نارا_وب_وب_جلب_كوريلاتيونس": "nara_wpe.wpe.get_correlations",
    "نارا_وب_وب_جلب_كوريلاتيونس_ف_2": "nara_wpe.wpe.get_correlations_v2",
    "نارا_وب_وب_جلب_كوريلاتيونس_ف_6": "nara_wpe.wpe.get_correlations_v6",
    "نارا_وب_وب_جلب_كوريلاتيونس_نارو": "nara_wpe.wpe.get_correlations_narrow",
    "نارا_وب_وب_جلب_كوريلاتيونس_نارو_ف_5": "nara_wpe.wpe.get_correlations_narrow_v5",
    "نارا_وب_وب_جلب_وركينج_شاب": "nara_wpe.wpe.get_working_shape",
    "نارا_وب_وب_سيجمينت_اكسيس": "nara_wpe.wpe.segment_axis",
    "نارا_وب_وب_نافذة_متوسط": "nara_wpe.wpe.window_mean",
    "نارا_وب_وب_نافذة_متوسط_سلو": "nara_wpe.wpe.window_mean_slow",
    "نارا_وب_وب_هيرميت": "nara_wpe.wpe.hermite",
    "نارا_وب_وب_وب_ف_0": "nara_wpe.wpe.wpe_v0",
    "نارا_وب_وب_وب_ف_6": "nara_wpe.wpe.wpe_v6",
    "نارا_وب_وب_وب_ف_7": "nara_wpe.wpe.wpe_v7",
    "نارا_وب_وب_وب_ف_8": "nara_wpe.wpe.wpe_v8",
    "نارا_وب_وب_ونلين_WPE": "nara_wpe.wpe.OnlineWPE",
    "نارا_وب_وب_ونلين_WPE_ستيب_بلوك": "nara_wpe.wpe.OnlineWPE.step_block",
    "نارا_وب_وب_ونلين_WPE_ستيب_فرام": "nara_wpe.wpe.OnlineWPE.step_frame",
    "نارا_وب_وب_ونلين_وب_ستيب": "nara_wpe.wpe.online_wpe_step",
    "نارا_وب_وتيلس_جلب_ستفت_سينتير_فريكوينسيس": "nara_wpe.utils.get_stft_center_frequencies",
    "نارا_وب_وتيلس_رول_زيروباد": "nara_wpe.utils.roll_zeropad",
    "نارا_وب_وتيلس_سبيكتروجرام": "nara_wpe.utils.spectrogram",
    "نارا_وب_وتيلس_سبيكتروجرام_إلى_ينيرجي_بير_فرام": "nara_wpe.utils.spectrogram_to_energy_per_frame",
    "نارا_وب_وتيلس_ستفت": "nara_wpe.utils.stft",
    "نارا_وب_وتيلس_ستفت_إلى_سبيكتروجرام": "nara_wpe.utils.stft_to_spectrogram",
    "نارا_وب_وتيلس_يستفت": "nara_wpe.utils.istft",
    "نارا_وب_وتيلس_يستفت_سينجل_تشانيل": "nara_wpe.utils.istft_single_channel",
}

NARA_WPE_CONSTS = {
}

IMPORT_MODULES = ['nara_wpe', 'nara_wpe.benchmark_online_wpe', 'nara_wpe.test_utils', 'nara_wpe.tf_wpe', 'nara_wpe.torch_wpe', 'nara_wpe.utils', 'nara_wpe.wpe']
IMPORT_CHECK = r"(?<![\w.])(?:nara_wpe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NARA_WPE_HELP = [
    "# nara_wpe - مكتبة nara_wpe للغة APL",
]

_NARA_WPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nara_wpe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NARA_WPE_CONSTS:
        return NARA_WPE_CONSTS[word]
    if word in NARA_WPE_FUNCS:
        return NARA_WPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NARA_WPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NARA_WPE_TOKEN.sub(_nara_wpe_replace, text)
