"""مولّد تلقائياً — مكتبة pymbar لـ APL.

مكتبة pymbar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymbar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMBAR_FUNCS = {
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس": "pymbar.testsystems.exponential_distributions.ExponentialTestCase",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_اناليتيكال_ستاندارد_ديفياتيونس": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.analytical_standard_deviations",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_اناليتيكال_فاريانسيس": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.analytical_variances",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_اناليتيكال_فري_ينيرجيس": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.analytical_free_energies",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_اناليتيكال_كس_سكواريد": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.analytical_x_squared",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_اناليتيكال_مينس": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.analytical_means",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_اناليتيكال_وبسيرفابل": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.analytical_observable",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_اناليتيكال_ينتروبيس": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.analytical_entropies",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_عينة": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.sample",
    "بيمبار_تيستسيستيمس_أسّي_ديستريبوتيونس_أسّي_تيست_كاس_يفينلي_سباسيد_يكسبونينتيالس": "pymbar.testsystems.exponential_distributions.ExponentialTestCase.evenly_spaced_exponentials",
    "بيمبار_تيستسيستيمس_تيميسيريس_كوريلاتيد_تيميسيريس_يكسامبل": "pymbar.testsystems.timeseries.correlated_timeseries_example",
    "بيمبار_تيستسيستيمس_جاوسيان_ورك_جاوسيان_ورك_يكسامبل": "pymbar.testsystems.gaussian_work.gaussian_work_example",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_اناليتيكال_ستاندارد_ديفياتيونس": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.analytical_standard_deviations",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_اناليتيكال_فاريانسيس": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.analytical_variances",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_اناليتيكال_فري_ينيرجيس": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.analytical_free_energies",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_اناليتيكال_مينس": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.analytical_means",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_اناليتيكال_وبسيرفابل": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.analytical_observable",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_اناليتيكال_ينتروبيس": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.analytical_entropies",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_عينة": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.sample",
    "بيمبار_تيستسيستيمس_هارمونيك_وسيلاتورس_هارمونيك_وسيلاتورس_تيست_كاس_يفينلي_سباسيد_وسيلاتورس": "pymbar.testsystems.harmonic_oscillators.HarmonicOscillatorsTestCase.evenly_spaced_oscillators",
    "بيمبار_تيميسيريس_ديتيكت_يكويليبراتيون": "pymbar.timeseries.detect_equilibration",
    "بيمبار_تيميسيريس_ديتيكت_يكويليبراتيون_بيناري_سيرتش": "pymbar.timeseries.detect_equilibration_binary_search",
    "بيمبار_تيميسيريس_ستاتيستيكال_ينيفيسينسي": "pymbar.timeseries.statistical_inefficiency",
    "بيمبار_تيميسيريس_ستاتيستيكال_ينيفيسينسي_فت": "pymbar.timeseries.statistical_inefficiency_fft",
    "بيمبار_تيميسيريس_ستاتيستيكال_ينيفيسينسي_مولتيبل": "pymbar.timeseries.statistical_inefficiency_multiple",
    "بيمبار_تيميسيريس_سوبسامبل_كوريلاتيد_بيانات": "pymbar.timeseries.subsample_correlated_data",
    "بيمبار_تيميسيريس_نورماليزيد_فلوكتواتيون_كوريلاتيون_فونكتيون": "pymbar.timeseries.normalized_fluctuation_correlation_function",
    "بيمبار_تيميسيريس_نورماليزيد_فلوكتواتيون_كوريلاتيون_فونكتيون_مولتيبل": "pymbar.timeseries.normalized_fluctuation_correlation_function_multiple",
    "بيمبار_تيميسيريس_ينتيجراتيد_اوتوكوريلاتيون_وقت": "pymbar.timeseries.integrated_autocorrelation_time",
    "بيمبار_تيميسيريس_ينتيجراتيد_اوتوكوريلاتيون_وقت_مولتيبل": "pymbar.timeseries.integrated_autocorrelation_timeMultiple",
    "بيمبار_فيس_FES": "pymbar.fes.FES",
    "بيمبار_فيس_FES_جلب_فيس": "pymbar.fes.FES.get_fes",
    "بيمبار_فيس_FES_جلب_كد": "pymbar.fes.FES.get_kde",
    "بيمبار_فيس_FES_جلب_كونفيدينك_ينتيرفالس": "pymbar.fes.FES.get_confidence_intervals",
    "بيمبار_فيس_FES_جلب_مبار": "pymbar.fes.FES.get_mbar",
    "بيمبار_فيس_FES_جلب_مك_بيانات": "pymbar.fes.FES.get_mc_data",
    "بيمبار_فيس_FES_جلب_ينفورماتيون_كريتيريا": "pymbar.fes.FES.get_information_criteria",
    "بيمبار_فيس_FES_جينيرات_فيس": "pymbar.fes.FES.generate_fes",
    "بيمبار_فيس_FES_عينة_باراميتير_ديستريبوتيون": "pymbar.fes.FES.sample_parameter_distribution",
    "بيمبار_كونفيدينسينتيرفالس_انديرسون_دارلينج": "pymbar.confidenceintervals.anderson_darling",
    "بيمبار_كونفيدينسينتيرفالس_جينيرات_كونفيدينك_ينتيرفالس": "pymbar.confidenceintervals.generate_confidence_intervals",
    "بيمبار_كونفيدينسينتيرفالس_ق_بلوت": "pymbar.confidenceintervals.qq_plot",
    "بيمبار_كونفيدينسينتيرفالس_وردير_ريبليكاتيس": "pymbar.confidenceintervals.order_replicates",
    "بيمبار_مبار_MBAR": "pymbar.mbar.MBAR",
    "بيمبار_مبار_MBAR_كومبوت_بيرتوربيد_فري_ينيرجيس": "pymbar.mbar.MBAR.compute_perturbed_free_energies",
    "بيمبار_مبار_MBAR_كومبوت_فري_ينيرجي_ديفيرينسيس": "pymbar.mbar.MBAR.compute_free_energy_differences",
    "بيمبار_مبار_MBAR_كومبوت_كوفاريانك_من_سومس": "pymbar.mbar.MBAR.compute_covariance_of_sums",
    "بيمبار_مبار_MBAR_كومبوت_مولتيبل_يكسبيكتاتيونس": "pymbar.mbar.MBAR.compute_multiple_expectations",
    "بيمبار_مبار_MBAR_كومبوت_وفيرلاب": "pymbar.mbar.MBAR.compute_overlap",
    "بيمبار_مبار_MBAR_كومبوت_يفيكتيف_عينة_رقم": "pymbar.mbar.MBAR.compute_effective_sample_number",
    "بيمبار_مبار_MBAR_كومبوت_يكسبيكتاتيونس": "pymbar.mbar.MBAR.compute_expectations",
    "بيمبار_مبار_MBAR_كومبوت_يكسبيكتاتيونس_ينير": "pymbar.mbar.MBAR.compute_expectations_inner",
    "بيمبار_مبار_MBAR_كومبوت_ينتروبي_اند_ينثالبي": "pymbar.mbar.MBAR.compute_entropy_and_enthalpy",
    "بيمبار_مبار_MBAR_ويغتس": "pymbar.mbar.MBAR.weights",
    "بيمبار_مبار_سولفيرس_ادابتيف": "pymbar.mbar_solvers.adaptive",
    "بيمبار_مبار_سولفيرس_بريكونديتيون_و_كن": "pymbar.mbar_solvers.precondition_u_kn",
    "بيمبار_مبار_سولفيرس_جاكس_بريكونديتيون_و_كن": "pymbar.mbar_solvers.jax_precondition_u_kn",
    "بيمبار_مبار_سولفيرس_جاكس_سيلف_كونسيستينت_حدّث": "pymbar.mbar_solvers.jax_self_consistent_update",
    "بيمبار_مبار_سولفيرس_جاكس_كور_ادابتيف": "pymbar.mbar_solvers.jax_core_adaptive",
    "بيمبار_مبار_سولفيرس_جاكس_مبار_W_نك": "pymbar.mbar_solvers.jax_mbar_W_nk",
    "بيمبار_مبار_سولفيرس_جاكس_مبار_جرادينت": "pymbar.mbar_solvers.jax_mbar_gradient",
    "بيمبار_مبار_سولفيرس_جاكس_مبار_سجل_W_نك": "pymbar.mbar_solvers.jax_mbar_log_W_nk",
    "بيمبار_مبار_سولفيرس_جاكس_مبار_هيسيان": "pymbar.mbar_solvers.jax_mbar_hessian",
    "بيمبار_مبار_سولفيرس_جاكس_مبار_وبجيكتيف": "pymbar.mbar_solvers.jax_mbar_objective",
    "بيمبار_مبار_سولفيرس_جاكس_مبار_وبجيكتيف_اند_جرادينت": "pymbar.mbar_solvers.jax_mbar_objective_and_gradient",
    "بيمبار_مبار_سولفيرس_جيت_ور_باس_بعد_بيتسيز": "pymbar.mbar_solvers.jit_or_pass_after_bitsize",
    "بيمبار_مبار_سولفيرس_سولف_مبار": "pymbar.mbar_solvers.solve_mbar",
    "بيمبار_مبار_سولفيرس_سولف_مبار_فور_كل_ستاتيس": "pymbar.mbar_solvers.solve_mbar_for_all_states",
    "بيمبار_مبار_سولفيرس_سولف_مبار_ونك": "pymbar.mbar_solvers.solve_mbar_once",
    "بيمبار_مبار_سولفيرس_سيلف_كونسيستينت_حدّث": "pymbar.mbar_solvers.self_consistent_update",
    "بيمبار_مبار_سولفيرس_فاليدات_ينبوتس": "pymbar.mbar_solvers.validate_inputs",
    "بيمبار_مبار_سولفيرس_مبار_W_نك": "pymbar.mbar_solvers.mbar_W_nk",
    "بيمبار_مبار_سولفيرس_مبار_جرادينت": "pymbar.mbar_solvers.mbar_gradient",
    "بيمبار_مبار_سولفيرس_مبار_سجل_W_نك": "pymbar.mbar_solvers.mbar_log_W_nk",
    "بيمبار_مبار_سولفيرس_مبار_هيسيان": "pymbar.mbar_solvers.mbar_hessian",
    "بيمبار_مبار_سولفيرس_مبار_وبجيكتيف": "pymbar.mbar_solvers.mbar_objective",
    "بيمبار_مبار_سولفيرس_مبار_وبجيكتيف_اند_جرادينت": "pymbar.mbar_solvers.mbar_objective_and_gradient",
    "بيمبار_وتيلس_باراميتير_خطأ": "pymbar.utils.ParameterError",
    "بيمبار_وتيلس_باوندس_خطأ": "pymbar.utils.BoundsError",
    "بيمبار_وتيلس_بيانات_خطأ": "pymbar.utils.DataError",
    "بيمبار_وتيلس_تشيك_و_نورماليزيد": "pymbar.utils.check_w_normalized",
    "بيمبار_وتيلس_فور_تيستينج_وسيلاتورس": "pymbar.utils_for_testing.oscillators",
    "بيمبار_وتيلس_فور_تيستينج_يكسبونينتيالس": "pymbar.utils_for_testing.exponentials",
    "بيمبار_وتيلس_كلن_إلى_كن": "pymbar.utils.kln_to_kn",
    "بيمبار_وتيلس_كن_إلى_ن": "pymbar.utils.kn_to_n",
    "بيمبار_وتيلس_كونفيرجينك_خطأ": "pymbar.utils.ConvergenceError",
    "بيمبار_وتيلس_لوجسوميكسب": "pymbar.utils.logsumexp",
    "بيمبار_وتيلس_نوع_كاست_بيرفورمانك_وارنينج": "pymbar.utils.TypeCastPerformanceWarning",
    "بيمبار_وتيلس_ينسور_نوع": "pymbar.utils.ensure_type",
    "بيمبار_وثير_يستيماتورس_بار": "pymbar.other_estimators.bar",
    "بيمبار_وثير_يستيماتورس_بار_زيرو": "pymbar.other_estimators.bar_zero",
    "بيمبار_وثير_يستيماتورس_بار_وفيرلاب": "pymbar.other_estimators.bar_overlap",
    "بيمبار_وثير_يستيماتورس_يكسب": "pymbar.other_estimators.exp",
    "بيمبار_وثير_يستيماتورس_يكسب_جاوس": "pymbar.other_estimators.exp_gauss",
}

PYMBAR_CONSTS = {
}

IMPORT_MODULES = ['pymbar', 'pymbar.confidenceintervals', 'pymbar.fes', 'pymbar.mbar', 'pymbar.mbar_solvers', 'pymbar.other_estimators', 'pymbar.testsystems.exponential_distributions', 'pymbar.testsystems.gaussian_work', 'pymbar.testsystems.harmonic_oscillators', 'pymbar.testsystems.timeseries', 'pymbar.timeseries', 'pymbar.utils', 'pymbar.utils_for_testing']
IMPORT_CHECK = r"(?<![\w.])(?:pymbar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMBAR_HELP = [
    "# pymbar - مكتبة pymbar للغة APL",
]

_PYMBAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymbar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMBAR_CONSTS:
        return PYMBAR_CONSTS[word]
    if word in PYMBAR_FUNCS:
        return PYMBAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMBAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMBAR_TOKEN.sub(_pymbar_replace, text)
